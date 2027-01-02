"""Haiku swarm: one worker per family of titles writes model(name, nums); the kernel judges it.

usage: swarm.py run CORPUS.json RUN_DIR [--families N] [--seed S] [--llm 20] [--verify 4]
                [--attempts 4] [--max-usd 20] [--week-stop 0.42] [--tag first|twin] [--effort low]
       swarm.py status RUN_DIR
Resumable: families with a finished record in RUN_DIR/<tag>.jsonl are skipped.
"""
import argparse, collections, hashlib, json, os, pathlib, random, re, subprocess, sys, threading, time, uuid
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(__file__).resolve().parent
JAIL_DIR = pathlib.Path("/tmp/jail/hardin")
JAIL_SH = os.environ.get("JAIL_SH") or str(HERE.parents[2] / "claude-workspace/scripts/jail.sh")
sys.path[:0] = [str(HERE), "/mnt/skills/user/dispatching-subagents/scripts"]
import claims as C
from headless_fanout import child_env

MODEL = {"haiku": "haiku", "sonnet": "sonnet"}


class Stop(Exception):
    pass


class LLM:
    def __init__(s, run, max_usd, week_stop, five_stop=0.93, manual="MANUAL.md"):
        s.ledger = run / "calls.jsonl"
        s.lock = threading.Lock()
        s.usd = 0.0
        if s.ledger.exists():
            s.usd = sum(json.loads(l).get("usd") or 0 for l in open(s.ledger))
        s.max_usd, s.week_stop, s.five_stop = max_usd, week_stop, five_stop
        s.quota = {}
        s.system = (HERE / manual).read_text()

    def ask(s, prompt, model, effort, meta, timeout=420, system=None):
        for tr in range(5):
            if s.usd >= s.max_usd:
                raise Stop("spending cap")
            if s.quota.get("seven_day", 0) >= s.week_stop:
                raise Stop("seven-day quota guard")
            while s.quota.get("five_hour", 0) >= s.five_stop and time.time() < s.quota.get("five_reset", 0):
                time.sleep(30)
            cmd = ["claude", "-p", "--model", model, "--effort", effort, "--output-format", "stream-json", "--verbose", "--tools", "",
                   "--strict-mcp-config", "--setting-sources", "", "--no-session-persistence", "--session-id", str(uuid.uuid4()),
                   "--system-prompt", system or s.system]
            t0 = time.time()
            try:
                p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=timeout, env=child_env(), cwd="/tmp")
                lines = p.stdout.splitlines()
            except subprocess.TimeoutExpired:
                lines = []
            res = None
            for l in lines:
                try:
                    d = json.loads(l)
                except ValueError:
                    continue
                if d.get("type") == "rate_limit_event":
                    w = d["rate_limit_info"].get("unifiedWindows") or {}
                    for k, v in w.items():
                        s.quota[k] = v.get("utilization", 0)
                        if k == "five_hour":
                            s.quota["five_reset"] = v.get("resetsAt", 0)
                elif d.get("type") == "result":
                    res = d
            ok = bool(res) and not res.get("is_error") and isinstance(res.get("result"), str)
            u = (res or {}).get("usage", {})
            row = dict(meta, t=int(t0), sec=round(time.time() - t0, 1), ok=ok, usd=(res or {}).get("total_cost_usd"), out=u.get("output_tokens"),
                       think=(u.get("output_tokens_details") or {}).get("thinking_tokens"), cr=u.get("cache_read_input_tokens"), model=model, effort=effort)
            if not ok:
                row["err"] = str((res or {}).get("result"))[:200]
            with s.lock:
                s.usd += row["usd"] or 0
                open(s.ledger, "a").write(json.dumps(row) + "\n")
            if ok:
                return res["result"]
            time.sleep(5 * (tr + 1) ** 2)
        raise RuntimeError("no answer after 5 tries")


def setup_jail():
    JAIL_DIR.mkdir(parents=True, exist_ok=True)
    for f in ("kernel.py", "claims.py", "lattice.py", "verify.py"):
        (JAIL_DIR / f).write_bytes((HERE / f).read_bytes())
    os.system("chmod -R a+rX %s" % JAIL_DIR)


def verify(instances, seconds, max_states=600000, gb=4):
    job = json.dumps(dict(instances=instances, seconds=seconds, max_states=max_states, gb=gb))
    cmd = ["sh", JAIL_SH, "-C", str(JAIL_DIR), "--", str(JAIL_DIR / "pypy/bin/pypy3"), "-B", str(JAIL_DIR / "verify.py"), "-"]
    try:
        p = subprocess.run(cmd, input=job, capture_output=True, text=True, timeout=len(instances) * (seconds * 2 + 15) + 30)
        out = [json.loads(l) for l in p.stdout.splitlines() if l.startswith("{")]
        err = p.stderr[-300:]
    except subprocess.TimeoutExpired as e:
        out = [json.loads(l) for l in (e.stdout or b"").decode().splitlines() if l.startswith("{") and l.endswith("}")]
        err = "killed"
    got = {r["id"] for r in out}
    return out + [dict(id=i["id"], status="timeout" if err == "killed" or "MemoryError" in err else "error", why="verifier ended: " + err) for i in instances if i["id"] not in got]


def pick(rows, k=4):
    """Test instances: the three cheapest plus one from the middle."""
    r = sorted(rows, key=lambda x: (x["growth"], x["id"]))
    out = r[:k - 1]
    if len(r) > k - 1:
        out.append(r[max(k - 1, len(r) // 2)])
    return out


def describe(rows):
    s = []
    for r in rows:
        s.append("%s: \"%s\"\n  nums = %s\n  first terms from n=%d: %s" % (r["id"], r["name"], C.nums(r["name"]), r["off"], ", ".join(r["data"][:9])))
    return "\n".join(s)


def prompt1(rows, tests):
    first = tests[0]
    t = "Write model(name, nums) for this family of %d OEIS entr%s. Entries it will be called on include:\n\n%s\n" % (
        len(rows), "y" if len(rows) == 1 else "ies", describe(tests))
    others = [r for r in rows if r not in tests]
    if others:
        t += "\nOther titles in the family:\n" + "\n".join("- " + r["name"] for r in others[:6]) + "\n"
    if first["notes"]:
        t += "\nComments on %s:\n%s\n" % (first["id"], "\n".join(first["notes"])[:900])
    if first["ex"]:
        t += "\nExamples given in %s:\n%s\n" % (first["id"], "\n".join(first["ex"])[:900])
    return t


def feedback(res, tests):
    by = {r["id"]: r for r in tests}
    L = []
    for r in res:
        if r["status"] == "match":
            L.append("%s: all %d published terms match." % (r["id"], r["matched"]))
        elif r["status"] == "mismatch":
            off = by[r["id"]]["off"]
            L.append("%s: WRONG at n=%d. Published from n=%d: %s. Your model gives: %s." % (r["id"], r["n"], off, ", ".join(r["want"]), ", ".join(r["got"])))
        elif r["status"] == "timeout":
            L.append("%s: too slow or too many states (%s). Use a smaller window or merge states." % (r["id"], r["why"]))
        else:
            L.append("%s: error: %s" % (r["id"], r["why"]))
    return "\n".join(L)


CODE = re.compile(r"```(?:python)?\s*\n(.*?)```", re.S)


def solve(fam, rows, llm, a, vsem, old=None):
    """old = (code, {id: failing result}, note): start from a model that fails on part of the family."""
    tests = pick(rows)
    if old:
        bad = sorted((r for r in rows if r["id"] in old[1]), key=lambda x: (x["growth"], x["id"]))
        tests = (bad[:2] + bad[len(bad) // 2:len(bad) // 2 + 1] if len(bad) > 2 else bad) + [r for r in tests if r["id"] not in old[1]][:2]
    base = prompt1(rows, tests)
    best, history, cannot = None, [], 0
    prompt = base
    if old:
        prompt += "\nA previous attempt:\n```python\n%s\n```\nThe checker says:\n%s\n%s\nFind the cause by working out the smallest wrong case by hand, then write a corrected model in full that is right for the whole family." % (
            old[0][:9000], feedback([r for i, r in old[1].items() if any(x["id"] == i for x in tests)], tests), old[2])
    for n in range(a.attempts):
        effort = a.effort if n < 2 else "medium" if n < 3 else "high"
        txt = llm.ask(prompt, a.model, effort, dict(fam=fid(fam), n=n, tag=a.tag))
        m = CODE.findall(txt)
        if not m:
            c = re.search(r"CANNOT:?\s*(.*)", txt)
            history.append(dict(cannot=(c[1] if c else txt)[:300]))
            cannot += 1
            if cannot >= 2:
                break
            prompt = base + ("\n(Check once more whether the title fits what the instructions can model; if it does, write the model, otherwise answer CANNOT.)\n")
            continue
        code = m[-1]
        with vsem:
            res = verify([dict(id=r["id"], code=code, name=r["name"], off=r["off"], data=r["data"]) for r in tests], a.seconds)
        nm = sum(r["status"] == "match" for r in res)
        nt = sum(r["status"] == "timeout" for r in res)
        history.append(dict(match=nm, timeout=nt, of=len(tests), why=[r.get("why", "")[:120] for r in res if r["status"] == "error"][:1]))
        score = (nm, nt)
        if best is None or score > best[0]:
            best = (score, code, res)
        if nm == len(tests):
            break
        if nm and nm + nt == len(tests) and n >= 1:
            break                                  # correct but heavy: left to the big machines
        prompt = base + "\nA previous attempt:\n```python\n%s\n```\nThe checker says:\n%s\n\nFind the cause by working out the smallest wrong case by hand, then write the corrected model in full." % (
            code[:9000], feedback(res, tests))
    rec = dict(fam=fam, fid=fid(fam), size=len(rows), tests=[r["id"] for r in tests], history=history)
    if best:
        rec.update(code=best[1], score=best[0], ok=best[0][0] > 0 and sum(best[0]) == len(tests), some=best[0][0] > 0)
    else:
        rec.update(ok=False, some=False)
    return rec


def fid(fam):
    return hashlib.sha1(fam.encode()).hexdigest()[:10]


def families(corpus, need_claims=True):
    fam = collections.defaultdict(list)
    for r in json.load(open(corpus))["rows"]:
        if r["claims"] or r["needs_link"] or not need_claims:
            fam[r["fam"]].append(r)
    return fam


def run(a):
    rd = pathlib.Path(a.run); rd.mkdir(parents=True, exist_ok=True)
    setup_jail()
    fam = families(a.corpus)
    recf = rd / (a.tag + ".jsonl")
    if a.only:
        ids = set(open(a.only).read().split())
        fam = {k: v for k, v in fam.items() if fid(k) in ids}
    old = {}
    if a.repair:                                   # RESULTS.jsonl,..:RUN.jsonl,..[:NOTES.json {id: text}]
        import fullrun as F
        rs, runs, notes = (a.repair.split(":") + [""])[:3]
        code, bad = F.codes(runs), F.best(rs)
        notes = json.load(open(notes)) if notes else {}
        for k in fam:
            f = {r["id"]: bad[r["id"]] for r in fam[k] if r["id"] in bad and (bad[r["id"]]["status"] in ("mismatch", "error") or r["id"] in notes)}
            if f and k in code:
                old[k] = (code[k], f, "\n".join(sorted({notes[i] for i in f if i in notes})))
        fam = {k: fam[k] for k in old}
    done = {json.loads(l)["fid"] for l in open(recf)} if recf.exists() else set()
    todo = [k for k in fam if fid(k) not in done]
    if a.families:
        random.Random(a.seed).shuffle(todo); todo = todo[:a.families]
    else:
        todo.sort(key=lambda k: -len(fam[k]))
    llm = LLM(rd, a.max_usd, a.week_stop, manual=a.manual)
    vsem, lock = threading.Semaphore(a.verify), threading.Lock()
    stop = []
    t0 = time.time(); cnt = collections.Counter()

    def job(k):
        if stop or (rd / "STOP").exists():
            return
        try:
            r = solve(k, fam[k], llm, a, vsem, old.get(k))
        except Stop as e:
            stop.append(str(e)); return
        except Exception as e:
            print("family failed", fid(k), repr(e)[:200], flush=True); return
        with lock:
            open(recf, "a").write(json.dumps(r) + "\n")
            cnt["fam"] += 1; cnt["ok"] += r["ok"]; cnt["some"] += r["some"]
            if cnt["fam"] % 20 == 0:
                print("%4ds %s of %d  $%.2f  quota %s" % (time.time() - t0, dict(cnt), len(todo), llm.usd, {k: v for k, v in llm.quota.items() if k != "five_reset"}), flush=True)

    with ThreadPoolExecutor(a.llm) as ex:
        list(ex.map(job, todo))
    print("finished", dict(cnt), "of", len(todo), "$%.3f" % llm.usd, llm.quota, "stopped: %s" % stop[0] if stop else "", "%.0fs" % (time.time() - t0))


def status(a):
    rd = pathlib.Path(a.run)
    calls = [json.loads(l) for l in open(rd / "calls.jsonl")]
    print("calls", len(calls), "failed", sum(not c["ok"] for c in calls), "$%.3f" % sum(c["usd"] or 0 for c in calls), "median s", sorted(c["sec"] for c in calls)[len(calls) // 2])
    for f in sorted(rd.glob("*.jsonl")):
        if f.name == "calls.jsonl":
            continue
        R = [json.loads(l) for l in open(f)]
        if not R or "fid" not in R[0]:
            continue
        print(f.stem, "families", len(R), "ok", sum(r["ok"] for r in R), "some", sum(r["some"] for r in R), "cannot", sum("code" not in r for r in R),
              "| sequences", sum(r["size"] for r in R), "in ok families", sum(r["size"] for r in R if r["ok"]),
              "| ok by attempt", dict(sorted(collections.Counter(len(r["history"]) for r in R if r["ok"]).items())))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("run"); r.add_argument("corpus"); r.add_argument("run")
    r.add_argument("--families", type=int, default=0); r.add_argument("--seed", type=int, default=1); r.add_argument("--llm", type=int, default=20)
    r.add_argument("--verify", type=int, default=4); r.add_argument("--attempts", type=int, default=4); r.add_argument("--max-usd", type=float, default=20)
    r.add_argument("--week-stop", type=float, default=0.42); r.add_argument("--tag", default="first"); r.add_argument("--effort", default="low")
    r.add_argument("--model", default="haiku"); r.add_argument("--seconds", type=int, default=25); r.add_argument("--only"); r.add_argument("--manual", default="MANUAL.md"); r.add_argument("--repair")
    s = sp.add_parser("status"); s.add_argument("run")
    a = ap.parse_args()
    (run if a.cmd == "run" else status)(a)
