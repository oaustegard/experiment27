"""Synchronous swarm: in each round every open family gets one worker call, then one Modal job checks
all the answers. Same prompts, same checker and same record format as swarm.py, which queues behind
this machine's CPUs.

usage: rounds.py CORPUS RUN_DIR --done A.jsonl,B.jsonl --tag rounds [--llm 40] [--attempts 4]
                 [--only FILE] [--limit N]
       rounds.py CORPUS RUN_DIR --fix RESULTS.jsonl,..:RUNS.jsonl,.. --tag fix
--fix gives a family's model back with the checker's messages for the sequences it fails on, wrong or
too large. Its records hold only models that settle at least one of those sequences.
"""
import argparse, collections, json, pathlib, random, re, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

import claims as C, fullrun as F, swarm as W

HERE = pathlib.Path(__file__).resolve().parent
RELAY = str(HERE.parents[2] / "claude-workspace/scripts/modal_relay.py")
VALUE = re.compile(r"-?n\.\.n|#\.\.n\b|#\.\.\(?n[+-]|-n\.\.|\(n\+#\)\.\.")
LENGTH = re.compile(r"length n\b|nX#|#Xn|\(n\+#\)X|X\(n\+#\)|#\.\.n[*-]|i=#\.\.n|n elements|n\+# elements")


PREV = "\nA previous attempt:\n```python\n%s\n```\nThe checker says:\n%s\n\n%s"
WRONG = "Find the cause by working out the smallest wrong case by hand, then write a corrected model in full that is right for the whole family."
SLIM = """The model is right where it finishes, but it needs too many states on the larger entries. Write a model of the same rule with far fewer states, in full. Ways to get there:
- keep only what later cells can still ask about: a sum, a count capped at the limit, a comparison result or an allowed set in place of raw cell values;
- drop a cell from the state as soon as its last use is past, and reject a partial array as soon as it can no longer be completed;
- if the rule determines a cell from earlier ones, compute it and do not branch;
- relabel values that play the same role into first-seen order, when the count allows it (multiply by the number of labelings);
- write an automaton of your own instead of a grid when the window holds much more than the rule needs."""


def modal(instances, work, seconds, states, gb, containers, limit=1500, per=1):
    """instances grouped by family -> {id: result}"""
    shutil.rmtree(work, ignore_errors=True); work.mkdir(parents=True)
    for f in ("kernel.py", "claims.py", "lattice.py", "verify.py"):
        shutil.copy2(HERE / f, work / f)
    shutil.copy2(HERE / "modal_job.py", work / "job.py")
    (work / "cfg.json").write_text(json.dumps(dict(gb=gb, timeout=limit, containers=containers)))
    g = [sum(instances[k:k + per], []) for k in range(0, len(instances), per)]
    (work / "jobs.json").write_text(json.dumps(dict(batches=g, seconds=seconds, max_states=states, gb=gb)))
    out = work.parent / (work.name + "-out"); shutil.rmtree(out, ignore_errors=True)
    p = subprocess.run([sys.executable, RELAY, "--dir", str(work), "--out", str(out), "--", "run", "job.py"], capture_output=True, text=True, timeout=limit + 900)
    (work.parent / (work.name + ".log")).write_text(p.stdout[-20000:] + p.stderr[-5000:])
    f = out / "results.jsonl"
    if not f.exists():
        raise SystemExit("Modal gave no results: " + (p.stdout + p.stderr)[-1500:])
    return [json.loads(l) for l in open(f)]


def main(a):
    rd = pathlib.Path(a.run); rd.mkdir(parents=True, exist_ok=True)
    fam = W.families(a.corpus, need_claims=not a.only)
    done = {r["fid"] for r in F.read(a.done) if r["some"]}       # unsolved families get a second chance here
    recf = rd / (a.tag + ".jsonl")
    if recf.exists():
        done |= {json.loads(l)["fid"] for l in open(recf)}
    if a.only:
        ids = set(open(a.only).read().split())
        fam = {k: v for k, v in fam.items() if W.fid(k) in ids}
    old = {}
    if a.fix:
        rs, runs = a.fix.split(":")
        bad, code = F.best(rs), F.codes(runs)
        for k in fam:
            f = {r["id"]: bad[r["id"]] for r in fam[k] if bad.get(r["id"], {}).get("status", "match") != "match"}
            if f and k in code:
                old[k] = (code[k], f)
        fam = {k: fam[k] for k in old}
    todo = sorted((k for k in fam if W.fid(k) not in done), key=lambda k: -len(fam[k]))[:a.limit or None]
    llm = W.LLM(rd, a.max_usd, a.week_stop)
    M1, M2 = (HERE / "MANUAL.md").read_text(), (HERE / "MANUAL2.md").read_text()
    st = {}
    for k in todo:
        rows = fam[k]; tests = W.pick(rows, 5)
        base = W.prompt1(rows, tests)
        st[k] = dict(tests=tests, base=base, prompt=base, best=None, history=[], cannot=0, two=bool(VALUE.search(k)) and not LENGTH.search(k), need=None)
        if k in old:
            code, bad = old[k]
            b = sorted((r for r in rows if r["id"] in bad), key=lambda r: (bad[r["id"]]["status"] == "timeout", r["growth"], r["id"]))
            b = b[:2] + b[len(b) // 2:len(b) // 2 + 1] if len(b) > 3 else b
            tests = b + [r for r in W.pick(rows) if r["id"] not in bad][:2]
            base = W.prompt1(rows, tests)
            big = all(bad[r["id"]]["status"] == "timeout" for r in b)
            s = base + PREV % (code[:9000], W.feedback([bad[r["id"]] for r in b], tests), SLIM if big else WRONG)
            st[k].update(tests=tests, base=base, prompt=s, two="lattice" in code, need={r["id"] for r in b})
    print(len(st), "families,", sum(s["two"] for s in st.values()), "with the second manual", flush=True)
    t0 = time.time()

    def finish(k):
        s = st.pop(k)
        rec = dict(fam=k, fid=W.fid(k), size=len(fam[k]), tests=[r["id"] for r in s["tests"]], history=s["history"], manual=2 if s["two"] else 1)
        if s["best"]:
            sc, code = s["best"]
            rec.update(code=code, score=sc, ok=sc[0] > 0 and sum(sc) == len(s["tests"]), some=sc[0] > 0)
        else:
            rec.update(ok=False, some=False)
        open(recf, "a").write(json.dumps(rec) + "\n")

    for n in range(a.attempts):
        def ask(k):
            s = st[k]
            eff = a.effort if n < 2 else "medium" if n < 3 else "high"
            try:
                return k, llm.ask(s["prompt"], a.model, eff, dict(fam=W.fid(k), n=n, tag=a.tag), system=M2 if s["two"] else M1)
            except W.Stop as e:
                return k, e
            except Exception as e:
                print("call failed", W.fid(k), repr(e)[:150], flush=True)
                return k, None
        with ThreadPoolExecutor(a.llm) as ex:
            ans = list(ex.map(ask, list(st)))
        batch, codes = [], {}
        for k, txt in ans:
            s = st[k]
            if isinstance(txt, W.Stop) or txt is None:
                finish(k) if txt is not None and s["best"] else st.pop(k)
                continue
            m = W.CODE.findall(txt)
            if not m:
                c = re.search(r"CANNOT:?\s*(.*)", txt)
                s["history"].append(dict(cannot=(c[1] if c else txt)[:300], manual=2 if s["two"] else 1))
                s["cannot"] += 1
                if s["cannot"] >= 2:
                    finish(k)
                else:
                    s["two"] = not s["two"]        # the other manual may fit
                    s["prompt"] = s["base"]
                continue
            codes[k] = m[-1]
            batch.append([dict(id=r["id"], code=m[-1], name=r["name"], off=r["off"], data=r["data"]) for r in s["tests"]])
        print("round %d: %d answers, %d models, %.0fs, $%.2f, quota %s" % (n, len(ans), len(batch), time.time() - t0, llm.usd, {k: v for k, v in llm.quota.items() if k != "five_reset"}), flush=True)
        if not batch:
            break
        random.Random(n).shuffle(batch)
        res = {r["id"]: r for r in modal(batch, rd / ("%s-r%d" % (a.tag, n)), a.seconds, a.max_states, 4, 90)}
        nok = 0
        for k, code in codes.items():
            s = st[k]
            rs = [res.get(r["id"], dict(id=r["id"], status="timeout", why="no result")) for r in s["tests"]]
            if s["need"]:                  # a repair counts only what the old model failed on
                gain = sum(r["status"] == "match" and r["id"] in s["need"] for r in rs)
                s["history"].append(dict(gain=gain, of=len(s["need"]), status=[r["status"] for r in rs]))
                if gain and (s["best"] is None or gain > s["best"][0][0]):
                    s["best"] = ((gain, 0), code)
                if gain == len(s["need"]) or n == a.attempts - 1:
                    nok += gain > 0
                    finish(k)
                else:
                    s["prompt"] = s["base"] + PREV % (code[:9000], W.feedback(rs, s["tests"]), SLIM if all(r["status"] in ("match", "timeout") for r in rs) else WRONG)
                continue
            nm = sum(r["status"] == "match" for r in rs); nt = sum(r["status"] == "timeout" for r in rs)
            s["history"].append(dict(match=nm, timeout=nt, of=len(rs), why=[r.get("why", "")[:120] for r in rs if r["status"] == "error"][:1]))
            if s["best"] is None or (nm, nt) > tuple(s["best"][0]):
                s["best"] = ((nm, nt), code)
            if nm == len(rs) or (nm and nm + nt == len(rs) and (n >= 1 or nm >= 2)) or n == a.attempts - 1:
                nok += nm > 0 and nm + nt == len(rs)
                finish(k)
                continue
            s["prompt"] = s["base"] + "\nA previous attempt:\n```python\n%s\n```\nThe checker says:\n%s\n\nFind the cause by working out the smallest wrong case by hand, then write the corrected model in full." % (code[:9000], W.feedback(rs, s["tests"]))
        print("   checked: %d solved, %d open, %.0fs" % (nok, len(st), time.time() - t0), flush=True)
        if not st:
            break
    for k in list(st):
        finish(k)
    print("finished $%.2f %.0fs" % (llm.usd, time.time() - t0))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("corpus"); ap.add_argument("run"); ap.add_argument("--done", default=""); ap.add_argument("--tag", default="rounds"); ap.add_argument("--only"); ap.add_argument("--fix")
    ap.add_argument("--llm", type=int, default=40); ap.add_argument("--attempts", type=int, default=4); ap.add_argument("--max-usd", type=float, default=20)
    ap.add_argument("--week-stop", type=float, default=0.45); ap.add_argument("--effort", default="low"); ap.add_argument("--model", default="haiku")
    ap.add_argument("--seconds", type=int, default=20); ap.add_argument("--max-states", type=int, default=800000); ap.add_argument("--limit", type=int, default=0)
    main(ap.parse_args())
