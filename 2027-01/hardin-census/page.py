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
    res = F.best(results)
    code = {F.sha(c): c for v in F.all_codes(runs).values() for c in v}
    P = json.load(open(prior))
    T = R.table(rows, res)
    fams = sorted({r["fam"] for r in rows})
    fi = {f: i for i, f in enumerate(fams)}
    used = collections.Counter()
    idx, det, models = [], [], {}
    for r, x, v, st in T:
        ok = x is not None and x["status"] == "match"
        s = CODE.get(st, "o")
        bad = not ok and any(c.get("fails_listed_data_at") is not None for c in r["claims"])      # no model, but the listed terms refute it
        if bad:
            s = "w"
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
            elif c.get("fails_listed_data_at") is not None:
                e["v"], e["n"] = "listed", c["fails_listed_data_at"]
            d["c"].append(e)
        if ok:
            k = (fi[r["fam"]], x["sha"])
            used[k] += 1
            models[k] = code[x["sha"]]
            d.update(m=x["matched"], s=x["raw"], N=x["N"], k="%d.%s" % k, nx=x["next"][:1])
            if x.get("extend"):
                d["e"] = x["extend"]["terms"]
            if x.get("twin", {}).get("equal"):
                d["tw"] = 1
            if x.get("true_recurrence"):
                d["tr"] = x["true_recurrence"]
        elif x is not None:
            d["why"] = {"timeout": "the computation needs too much time or memory", "mismatch": "the counting model does not give all the listed terms", "error": "the counting model stops with an error on this title"}[x["status"]]
        else:
            d["why"] = "no worker wrote a working counting model for its title"
        if r["id"] in P["P"]:
            d["p"] = P["P"][r["id"]][0][0]
        elif r["id"] in P["oeis"]:
            d["p"] = "oeis"
        det.append(d)

    def put(name, o):
        b = gzip.compress(json.dumps(o, separators=(",", ":"), ensure_ascii=False).encode(), 9, mtime=0)
        (out / name).write_bytes(b)
        return len(b)
    size = put("index.json.gz", idx)
    for k in range(0, len(det), PER):
        size += put("d%d.json.gz" % (k // PER), det[k:k + PER])
    ms = {"%d.%s" % k: c for k, c in models.items()}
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
            what += ". The correct generating function is " + e["correct_gf"]
        elif e.get("correct_from") is not None:
            what += ". The correct recurrence has order %d and is true from n = %d on" % (e["correct_order"], e["correct_from"])
        W.append([e["id"], e["by"], {"closed form by residue": "closed form"}.get(e["kind"], e["kind"]), what + "."])
    n = len({e["id"] for e in E})
    assert all(e["seen_in_listed_terms"] for e in E)
    sp, tp = q["starts"], b["starts"]
    note = ("%d formulas in %d entries are wrong as printed. In each case the entry itself lists a term that the formula gets wrong. "
            "The census found no formula that matches all the listed terms and fails later." % (len(E), n))
    evidence = ("There is evidence that this is rare. R. H. Hardin often printed the first n for which a recurrence works. The workers never saw those numbers, and the counting models agree with {:,} of {:,} of them. In one of the two others, the entry is wrong. In the other, the recurrence works earlier than the entry says. "
                "The OEIS also has longer lists of terms. For {:,} sequences chosen at random, the counting models gave the right value for all {:,} terms. "
                "For most titles a second worker wrote another counting model without seeing the first. Both gave the listed terms for {:,} sequences, and in every case the two were proved to give the same count for every n.").format(
                sp["same"] + tp["same"], sum(sp.values()) + sum(tp.values()), q["held_out"]["sequences"], q["held_out"]["terms"], q["twin"]["equal"])
    assert sp["earlier"] + tp.get("earlier", 0) == 1 and sp.get("later", 0) + tp["later"] == 1
    assert q["twin"]["equal"] == q["twin"]["compared"] and not q["held_out"]["failures"]
    (out / "wrong.json").write_text(json.dumps(dict(rows=W, note=note, evidence=evidence), ensure_ascii=False))
    print(len(idx), "sequences", collections.Counter(x[1] for x in idx), len(ms), "models", round(size / 1e6, 2), "MB in", len(list(out.glob("*"))), "files")


if __name__ == "__main__":
    main(*sys.argv[1:7])
