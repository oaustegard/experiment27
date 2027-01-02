"""Full verification: every sequence of every solved family, not only the worker's test instances.

usage: fullrun.py jobs CORPUS OUT.json --runs A.jsonl,B.jsonl [--results R1.jsonl,...] [--seconds 20]
                [--batch 20] [--sample N] [--twin T.jsonl] [--bfiles DIR] [--max-states 600000] [--gb 4] [--redo STATUS,..]
       fullrun.py local OUT.json RESULTS.jsonl [--workers 3]       run the batches here, in the jail
       fullrun.py stamp JOBS.json RESULTS.jsonl                note in each result the hash of the model that gave it
       fullrun.py tally CORPUS R1.jsonl,R2.jsonl,...
"""
import argparse, collections, hashlib, json, pathlib, random, sys
from concurrent.futures import ThreadPoolExecutor

RANK = {"match": 3, "mismatch": 2, "error": 1, "timeout": 0}


def read(files):
    for f in files.split(",") if files else []:
        for l in open(f):
            yield json.loads(l)


def best(files):
    """Last word per sequence: a later match replaces anything; otherwise the later result wins."""
    out = {}
    for r in read(files):
        o = out.get(r["id"])
        if o is None or not (o["status"] == "match" and r["status"] != "match"):
            out[r["id"]] = r
    return out


def codes(files):
    c = {}
    for r in read(files):
        if r.get("code") and r.get("some"):
            c[r["fam"]] = r["code"]
    return c


def all_codes(files):
    """Every model of each family that matched something, latest first."""
    c = collections.defaultdict(list)
    for r in read(files):
        if r.get("code") and r.get("some") and r["code"] not in c[r["fam"]]:
            c[r["fam"]].insert(0, r["code"])
    return c


def sha(code):
    return hashlib.sha1(code.encode()).hexdigest()[:10]


def stamp(a):
    """`model` is an index into the codes of one run; the hash still names the model after runs are merged."""
    c = {i["id"]: i["codes"] for b in json.load(open(a.jobs))["batches"] for i in b}
    rs = list(read(a.res))
    for r in rs:
        if r["status"] == "match":
            r["sha"] = sha(c[r["id"]][r.get("model") or 0])
    pathlib.Path(a.res).write_text("".join(json.dumps(r) + "\n" for r in rs))


def bfile(d, i):
    p = pathlib.Path(d) / ("b%s.txt" % i[1:])
    if not p.exists():
        return None
    out = {}
    for l in p.read_text(errors="replace").splitlines():
        w = l.split()
        if len(w) >= 2 and not l.startswith("#"):
            try:
                out[int(w[0])] = str(int(w[1]))
            except ValueError:
                return None
    return out or None


def jobs(a):
    rows = json.load(open(a.corpus))["rows"]
    code, twin = all_codes(a.runs), codes(a.twin) if a.twin else {}
    have = best(a.results) if a.results else {}
    redo = set(a.redo.split(",")) if a.redo else set()
    ids = set(open(a.ids).read().split()) if a.ids else None
    todo = []
    for r in rows:
        if r["fam"] not in code or (ids is not None and r["id"] not in ids):
            continue
        h = have.get(r["id"])
        if h is not None and h["status"] not in redo and ids is None:
            continue
        i = {k: r[k] for k in ("id", "name", "off", "data", "claims", "growth")}
        i["codes"] = code[r["fam"]]
        if a.correct:
            i["correct"] = True
        if twin.get(r["fam"]):
            i["code2"] = twin[r["fam"]]
        if a.bfiles:
            b = bfile(a.bfiles, r["id"])
            if b:
                i["extend"] = b
        todo.append(i)
    random.Random(5).shuffle(todo)
    if a.sample:
        todo = todo[:a.sample]
    B = [todo[k:k + a.batch] for k in range(0, len(todo), a.batch)]
    json.dump(dict(batches=B, seconds=a.seconds, max_states=a.max_states, gb=a.gb), open(a.out, "w"))
    print(len(todo), "instances in", len(B), "batches")


def local(a):
    import swarm as W
    W.setup_jail()
    J = json.load(open(a.out))
    done = {r["id"] for r in read(a.res)} if pathlib.Path(a.res).exists() else set()
    f = open(a.res, "a")

    def go(b):
        b = [i for i in b if i["id"] not in done]
        rs = W.verify(b, J["seconds"], J["max_states"], J["gb"]) if b else []
        for r in rs:
            f.write(json.dumps(r) + "\n")
        f.flush()

    with ThreadPoolExecutor(a.workers) as ex:
        for k, _ in enumerate(ex.map(go, J["batches"])):
            if k % 20 == 0:
                print(k, "of", len(J["batches"]), flush=True)
    print("done")


def tally(a):
    R = best(a.results)
    rows = {r["id"]: r for r in json.load(open(a.corpus))["rows"]}
    print(len(R), "sequences:", dict(collections.Counter(r["status"] for r in R.values())), "| seconds", round(sum(r.get("sec") or 0 for r in read(a.results))))
    v, seq = collections.Counter(), collections.Counter()
    for i, r in R.items():
        if r["status"] != "match":
            continue
        vs = [c["verdict"] for c in r["claims"]]
        v.update(vs)
        seq["none" if not vs else "refuted" if "refuted" in vs else "proved" if set(vs) == {"proved"} else "mixed"] += 1
    print("claims", dict(v), "| sequences", dict(seq))
    print("errors", collections.Counter((r.get("why") or "")[:70] for r in R.values() if r["status"] in ("error", "timeout")).most_common(12))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    j = sp.add_parser("jobs"); j.add_argument("corpus"); j.add_argument("out"); j.add_argument("--runs", required=True)
    j.add_argument("--correct", action="store_true")
    for k in ("results", "twin", "bfiles", "redo", "ids"):
        j.add_argument("--" + k)
    for k, d in (("seconds", 20), ("batch", 20), ("sample", 0), ("max-states", 600000), ("gb", 4)):
        j.add_argument("--" + k, type=int, default=d)
    l = sp.add_parser("local"); l.add_argument("out"); l.add_argument("res"); l.add_argument("--workers", type=int, default=3)
    s = sp.add_parser("stamp"); s.add_argument("jobs"); s.add_argument("res")
    t = sp.add_parser("tally"); t.add_argument("corpus"); t.add_argument("results")
    a = ap.parse_args()
    dict(jobs=jobs, local=local, stamp=stamp, tally=tally)[a.cmd](a)
