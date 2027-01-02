"""Numbers about the swarm itself: calls, list price, and on which attempt a family was solved.

usage: swarmstats.py CORPUS.json OUT.json LABEL=CALLS.jsonl:RUN.jsonl[:RUN2.jsonl] ..."""
import collections, json, sys


def read(f):
    return [json.loads(l) for l in open(f) if l.strip()]


def main(corp, out, *parts):
    size = collections.Counter(r["fam"] for r in json.load(open(corp))["rows"])
    S, tot = {}, collections.Counter()
    for p in parts:
        label, files = p.split("=")
        calls, *runs = files.split(":")
        C = read(calls)
        d = dict(calls=len(C), usd=round(sum(c.get("usd") or 0 for c in C), 2), output_tokens=sum(c.get("out") or 0 for c in C), median_seconds=sorted(c["sec"] for c in C)[len(C) // 2])
        R = [r for f in runs for r in read(f)]
        when = collections.Counter()
        for r in R:
            if r["some"]:
                k = next((i for i, h in enumerate(r["history"]) if h.get("match") or h.get("gain")), None)
                when["attempt %d" % (k + 1) if k is not None else "unknown"] += 1
        d.update(families=len(R), solved=sum(r["some"] for r in R), solved_on=dict(sorted(when.items())), sequences_in_solved=sum(size[r["fam"]] for r in R if r["some"]))
        S[label] = d
        tot.update(calls=d["calls"], usd=d["usd"], output_tokens=d["output_tokens"])
    S["total"] = dict(calls=tot["calls"], usd=round(tot["usd"], 2), output_tokens=tot["output_tokens"])
    json.dump(S, open(out, "w"), indent=1)
    print(json.dumps(S, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:])
