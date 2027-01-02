"""Build web/data/ for the lookup page from the final results.

usage: page.py CORPUS.json RESULTS.jsonl RUNS.jsonl,... PRIOR.json ERRATA.json SUMMARY.json
Shards are gzip JSON, opened in the browser with DecompressionStream."""
import collections, gzip, json, pathlib, sys
import fullrun as F, report as R

PER = 400
CODE = {"proved": "p", "range": "w", "false": "w", "undecided": "u", "no formula read": "n"}


def main(corp, results, runs, prior, errata, summary):
    out = pathlib.Path(__file__).resolve().parent / "web" / "data"
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.gz"):
        f.unlink()
    rows = json.load(open(corp))["rows"]
    res, codes = F.best(results), F.all_codes(runs)
    P = json.load(open(prior))
    T = R.table(rows, res)
    fams = sorted({r["fam"] for r in rows})
    fi = {f: i for i, f in enumerate(fams)}
    used = collections.Counter()
    idx, det, models = [], [], {}
    for r, x, v, st in T:
        ok = x is not None and x["status"] == "match"
        s = CODE.get(st, "o")
        idx.append([int(r["id"][1:]), s, r["name"]])
        d = dict(o=r["off"], t=r["data"][:12], c=[])
        for i, c in enumerate(r["claims"]):
            e = dict(x=c["text"], f=min([int(n) for n, _ in c["values"]] or [c["from"]]))       # first n the formula speaks about
            if ok:
                y = x["claims"][i]
                e["v"] = v[i]
                for a, b in (("valid_from", "g"), ("holds_from", "h"), ("n", "n"), ("true", "tv"), ("rec", "r")):
                    if y.get(a) is not None:
                        e[b] = y[a]
            d["c"].append(e)
        if ok:
            k = (fi[r["fam"]], x.get("model", 0))
            used[k] += 1
            models[k] = codes[r["fam"]][k[1]]
            d.update(m=x["matched"], s=x["raw"], N=x["N"], k="%d.%d" % k, nx=x["next"][:1])
            if x.get("extend"):
                d["e"] = x["extend"]["terms"]
            if x.get("twin", {}).get("equal"):
                d["tw"] = 1
            if x.get("true_recurrence"):
                d["tr"] = x["true_recurrence"]
        elif x is not None:
            d["why"] = {"timeout": "too many states for the budget", "mismatch": "the model does not reproduce the listed terms", "error": "the model fails on this title"}[x["status"]]
        if r["id"] in P["P"]:
            d["p"] = P["P"][r["id"]][0][0]
        det.append(d)

    def put(name, o):
        b = gzip.compress(json.dumps(o, separators=(",", ":"), ensure_ascii=False).encode(), 9, mtime=0)
        (out / name).write_bytes(b)
        return len(b)
    size = put("index.json.gz", idx)
    for k in range(0, len(det), PER):
        size += put("d%d.json.gz" % (k // PER), det[k:k + PER])
    ms = {"%d.%d" % k: c for k, c in models.items()}
    shard = collections.defaultdict(dict)
    for k, c in ms.items():
        shard[int(k.split(".")[0]) // 150][k] = c
    for k, c in shard.items():
        size += put("m%d.json.gz" % k, c)
    E, S = json.load(open(errata)), json.load(open(summary))
    q, b = S["sequences"], S["table lines"]
    W = []
    for e in E:
        what = e["what"][0].upper() + e["what"][1:]
        if e.get("correct_gf") and len(e["correct_gf"]) < 200:
            what += "; the generating function is " + e["correct_gf"]
        elif e.get("correct_from") is not None:
            what += "; the correct recurrence has order %d and starts at n = %d" % (e["correct_order"], e["correct_from"])
        W.append([e["id"], e["by"], {"closed form by residue": "closed form"}.get(e["kind"], e["kind"]), what + "."])
    n = len({e["id"] for e in E})
    (out / "wrong.json").write_text(json.dumps(dict(rows=W, note=(
        "%d formulas in %d entries are wrong as printed. Every one already disagrees with a term listed in its own entry. No formula that fits all its listed terms failed later." if all(e["seen_in_listed_terms"] for e in E) else
        "%d formulas in %d entries are wrong as printed.") % (len(E), n),
        evidence="Three checks speak against that. R. H. Hardin printed the first n at which a recurrence starts to work for {:,} recurrences of sequences and tables, and the models, which never saw it, give the same n in all but {}. A second model, written from scratch, was proved equal to the first for {:,} of {:,} sequences where both could be compared. {:,} terms from longer OEIS lists, which the models also never saw, all match.".format(
            sum(q["starts"].values()) + sum(b["starts"].values()), sum(v for s in (q, b) for k, v in s["starts"].items() if k != "same"),
            q["twin"]["equal"], q["twin"]["compared"], q["held_out"]["terms"])), ensure_ascii=False))
    print(len(idx), "sequences", collections.Counter(x[1] for x in idx), len(ms), "models", round(size / 1e6, 2), "MB in", len(list(out.glob("*"))), "files")


if __name__ == "__main__":
    main(*sys.argv[1:7])
