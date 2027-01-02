"""The numbers the writeup cites that are not in summary.json.

usage: checks.py CORPUS.json TABLES.json RESULTS.jsonl,... TABLE_RESULTS.jsonl,... RUNS.jsonl,... ERRATA.json RESULTS_DIR MODAL_USD"""
import collections, json, pathlib, sys
import fullrun as F


def main(corp, tabs, results, tres, runs, errata, d, usd):
    d = pathlib.Path(d); S = json.load(open(d / "summary.json")); E = json.load(open(errata))
    q, b = S["sequences"], S["table lines"]
    rows = json.load(open(corp))["rows"]; res = F.best(results); code = F.codes(runs)
    st, od = [collections.Counter(q[k]) + collections.Counter(b[k]) for k in ("starts", "orders")]
    h = q["held_out"]
    later = [r["id"] for r in rows if res.get(r["id"], {}).get("status") not in (None, "match") and r["fam"] in code]
    C = dict(starts=dict(same=st["same"], total=sum(st.values())), orders=dict(same=od["same"], total=sum(od.values())),
             held_out=dict(same=h["terms"] if not h["failures"] else None, total=h["terms"]),
             families=len({r["fam"] for r in rows}), modal_usd=float(usd),
             open=dict(sequences=sum(r["fam"] not in code for r in rows), families=len({r["fam"] for r in rows if r["fam"] not in code}), too_large=len(later)),
             pinned=q["pinned"])
    (d / "checks.json").write_text(json.dumps(C, indent=1))
    kinds = collections.Counter(("Hardin" if "Hardin" in (e["by"] or "") else e["by"] or "?") for e in E)
    X = dict(formulas=len(E), entries=len({e["id"] for e in E}), hardin=kinds["Hardin"], by=dict(kinds), false=sum("correct_recurrence" in e for e in E),
             without_model=sum(not e["modelled"] for e in E), seen=sum(e["seen_in_listed_terms"] for e in E))
    (d / "errata_summary.json").write_text(json.dumps(X, indent=1))
    print(json.dumps(C), json.dumps(X))


if __name__ == "__main__":
    main(*sys.argv[1:])
