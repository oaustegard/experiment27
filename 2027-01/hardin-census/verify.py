"""Run worker-written models against OEIS entries. Called inside the jail, under PyPy.

usage: verify.py JOB.json   (or - for stdin) -> one JSON line per instance on stdout
JOB: {"instances": [{"id", "code", "code2"?, "name", "off", "data": [..], "claims": [..]}],
      "max_states", "seconds"}
With code2 (an independently written model), the two automata are proved equal for all n.
"""
import collections, functools, itertools, json, math, os, re, signal, string, sys, time, resource
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kernel as K
import lattice as Lt
import claims as C

sys.setrecursionlimit(20000)
ALLOWED = {m.__name__: m for m in (collections, functools, itertools, math, re, string)}
ALLOWED["heapq"] = __import__("heapq"); ALLOWED["bisect"] = __import__("bisect"); ALLOWED["operator"] = __import__("operator")


RANK = {"match": 3, "timeout": 2, "mismatch": 1, "error": 0}


class Alarm(Exception):
    pass


def on_alarm(*a):
    raise Alarm()


def load(code):
    import builtins
    def imp(name, g=None, l=None, fromlist=(), level=0):
        if name.split(".")[0] in ALLOWED:
            return __import__(name, g, l, fromlist, level)
        if name == "kernel":
            return K
        raise ImportError("module %s is not available" % name)
    b = dict(vars(builtins)); b["__import__"] = imp
    for k in ("open", "exec", "eval", "input", "compile", "breakpoint"):
        b.pop(k, None)
    env = {"__builtins__": b, "__name__": "model", "grid": K.grid, "automaton": K.automaton,
           "lattice": Lt.lattice, "lattice_sum": Lt.lattice_sum}
    env.update(ALLOWED)
    exec(compile(code, "model.py", "exec"), env)
    if "model" not in env:
        raise K.ModelError("the code defines no function model(name, nums)")
    return env["model"]


def build(code, inst, max_states, seconds):
    m = load(code)(inst["name"], C.nums(inst["name"]))
    if isinstance(m, dict) and "lattice" in m:
        return Lt.LatticeCount(m, seconds=seconds)
    if not isinstance(m, dict) or "step" not in m:
        raise K.ModelError("model() must return grid(...), automaton(...) or lattice(...)")
    return K.Chain(m, max_states=max_states, seconds=seconds)


def one(inst, max_states, seconds):
    t0 = time.time()
    out = {"id": inst["id"]}
    signal.signal(signal.SIGALRM, on_alarm)
    signal.alarm(int(seconds * 1.5) + 5)
    try:
        ch = build(inst["code"], inst, max_states, seconds)
        out.update(raw=ch.raw_states, N=ch.N)
        off, data = inst["off"], [int(x) for x in inst["data"]]
        got = [ch.a(off + i) for i in range(min(len(data), 8))]
        bad = None
        for i, v in enumerate(data):
            g = ch.a(off + i)
            if g is None:
                raise K.ModelError("the model has no value for n=%d (shift too small)" % (off + i))
            if g != v:
                bad = i
                break
        if bad is not None:
            out.update(status="mismatch", n=off + bad, want=[str(x) for x in data[:8]], got=[str(x) for x in got],
                       matched=bad)
            return out
        out.update(status="match", matched=len(data))
        out["claims"] = []
        for c in inst.get("claims", []):
            try:
                if c.get("order"):
                    v, co, how = K.decide_order(ch, c)
                    r = {"verdict": v, "how": how}
                    if co:
                        r["rec"] = [str(x) for x in co]
                        r["valid_from"] = K.first_valid(ch, {"rec": co, "from": c["from"] - c["order"] + len(co)}, inst["off"])
                    elif v == "refuted":
                        tr = K.true_recurrence(ch, off)
                        r["holds_from"] = max(tr[1], off + c["order"]) if tr and len(tr[0]) <= c["order"] else None
                        r["rec"] = tr and [str(x) for x in tr[0]]
                    out["claims"].append(r)
                    continue
                v, n, how = K.decide(ch, c)
                r = {"verdict": v, "how": how}
                if v == "refuted":
                    r["n"] = n
                    r["true"] = str(ch.a(n))
                    try:
                        r["holds_from"] = K.eventually(ch, c)
                    except K.Budget as e:
                        r["holds_from"] = "unknown: " + str(e)
                elif c.get("rec") and c["kind"] == "recurrence":
                    r["valid_from"] = K.first_valid(ch, c, inst["off"])
            except K.ModelError as e:
                r = {"verdict": "error", "how": str(e)}
            except K.Budget as e:
                r = {"verdict": "undecided", "how": str(e)}
            out["claims"].append(r)
        ch.deadline = time.time() + seconds / 2
        last = off + len(data) - 1
        out["next"] = [str(ch.a(last + k)) for k in range(1, 4)]
        if inst.get("extend"):           # held-out terms (b-file), {n: value}
            ext = {int(k): int(v) for k, v in inst["extend"].items()}
            bad = [n for n in sorted(ext) if n >= off and ch.a(n) != ext[n]]
            out["extend"] = {"terms": len(ext), "first_bad": bad[0] if bad else None}
        if inst.get("correct"):
            tr = K.true_recurrence(ch, off)
            out["true_recurrence"] = None if tr is None else {"rec": [str(x) for x in tr[0]], "from": tr[1]}
        if inst.get("order") and isinstance(ch, K.Chain):
            out["order"] = K.minimal_recurrence(ch)
        if inst.get("code2"):
            c2 = build(inst["code2"], inst, max_states, seconds)
            # Two automata: both sequences satisfy recurrences of order <= N1 and N2, so their
            # difference is zero for all n once it is zero at N1+N2 consecutive n.
            # Two lattice counts: see LatticeCount.same_as. Mixed: from its threshold T on a
            # quasi-polynomial satisfies a recurrence of order L*(D+1), so compare T+N1+N2 terms.
            if isinstance(ch, Lt.LatticeCount) and isinstance(c2, Lt.LatticeCount):
                bad = ch.same_as(c2, off)
            else:
                T = max(getattr(ch, "T", 0), getattr(c2, "T", 0), off)
                bad = next((n for n in range(off, T + ch.N + c2.N + 1) if ch.a(n) != c2.a(n)), None)
            out["twin"] = {"N2": c2.N, "equal": bad is None, "first_bad": bad}
    except Alarm:
        out.update(status="timeout", why="stopped after %d s" % (seconds * 1.5))
    except K.Budget as e:
        out.update(status="timeout", why=str(e))
    except MemoryError:
        out.update(status="timeout", why="out of memory")
    except RecursionError:
        out.update(status="error", why="RecursionError")
    except AssertionError as e:
        out.update(status="error", why="AssertionError: %s" % e)
    except BaseException as e:
        import traceback
        tb = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == "model.py"]
        out.update(status="error", why="%s: %s%s" % (type(e).__name__, str(e)[:300], " (your line %d)" % tb[-1].lineno if tb else ""))
    finally:
        signal.alarm(0)
        out["sec"] = round(time.time() - t0, 2)
    return out


if __name__ == "__main__":
    job = json.load(sys.stdin if sys.argv[1] == "-" else open(sys.argv[1]))
    gb = int(job.get("gb", 5))
    try:
        resource.setrlimit(resource.RLIMIT_AS, (gb << 30, gb << 30))
    except (ValueError, OSError):
        pass
    real = os.dup(1)
    os.dup2(2, 1)                       # a model that prints cannot corrupt the results
    for inst in job["instances"]:
        r = None
        for k, code in enumerate(inst.get("codes") or [inst.get("code")]):       # several models: the first that matches
            q = one(dict(inst, code=code), job.get("max_states", 400000), job.get("seconds", 60))
            q["model"] = k
            if r is None or RANK[q["status"]] > RANK[r["status"]]:
                r = q
            if r["status"] == "match":
                break
        os.write(real, (json.dumps(r) + "\n").encode())
