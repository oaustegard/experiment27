"""The numbers the writeup cites that are not in summary.json.

usage: checks.py CORPUS.json TABLES.json RESULTS.jsonl,... TABLE_RESULTS.jsonl,... RUNS.jsonl,... ERRATA.json RESULTS_DIR MODAL_USD [LATER_CORPUS.json]

LATER_CORPUS: the corpus built again after more of Hardin's linked files had arrived; only its linked recurrences are used."""
import collections, json, pathlib, sys
import fullrun as F, report as R


def main(corp, _tables, results, _table_results, runs, errata, d, usd, later_corpus=None):
    d = pathlib.Path(d); S = json.load(open(d / "summary.json")); E = json.load(open(errata))
    q, b = S["sequences"], S["table lines"]
    rows = json.load(open(corp))["rows"]; res = F.best(results); code = F.codes(runs)
    st, od = [collections.Counter(q[k]) + collections.Counter(b[k]) for k in ("starts", "orders")]
    h = q["held_out"]
    link = collections.Counter()          # entries that only name an order: our coefficients against Hardin's linked file
    files = {r["id"]: [c for c in r["claims"] if c.get("where") == "link" and c.get("rec")] for r in json.load(open(later_corpus or corp))["rows"]}
    for r in rows:
        x = res.get(r["id"])
        if x and x["status"] == "match":
            for b, y in zip(r["claims"], x["claims"]):
                if b["kind"] == "order" and y.get("rec"):
                    link.update([str(v) for v in a["rec"]] == [str(v) for v in y["rec"]] for a in files[r["id"]])
    later = [r["id"] for r in rows if res.get(r["id"], {}).get("status") not in (None, "match") and r["fam"] in code]
    C = dict(starts=dict(same=st["same"], total=sum(st.values())), orders=dict(same=od["same"], total=sum(od.values())),
             held_out=dict(same=h["terms"] if not h["failures"] else None, total=h["terms"]),
             linked=dict(same=link[True], total=sum(link.values())),
             families=len({r["fam"] for r in rows}), modal_usd=float(usd),
             open=dict(sequences=sum(r["fam"] not in code for r in rows), families=len({r["fam"] for r in rows if r["fam"] not in code}), too_large=len(later)),
             pinned=q["pinned"])
    dec = collections.Counter()
    for r in rows:
        x = res.get(r["id"])
        if x and x["status"] == "match":
            dec.update("hardin" if "Hardin" in (c.get("by") or "") else "others" for c, y, o in zip(r["claims"], x["claims"], R.once(r["claims"])) if o and y["verdict"] in ("proved", "refuted"))
    dec.update("hardin" if "Hardin" in (e["by"] or "") else "others" for e in E if not e["modelled"])       # refuted by the listed terms alone
    C["decided_by_author"] = dict(dec); C["decided"] = sum(dec.values()); C["undecided"] = q["formulas"] - C["decided"]
    C["sequences_decided"] = sum(q["status"][k] for k in ("proved", "range", "false"))
    C["sequences_unproved"] = dict(no_working_model_or_too_large=C["open"]["sequences"] + C["open"]["too_large"] - sum(not e["modelled"] for e in E), no_formula_read=q["status"]["no formula read"], undecided=q["status"]["undecided"])
    ck = collections.Counter()            # fully proved sequences whose model also agrees with something its worker never saw
    for r in rows:
        x = res.get(r["id"])
        if x and x["status"] == "match" and r["claims"] and all(y["verdict"] == "proved" for y in x["claims"]):
            z = list(zip(r["claims"], x["claims"]))
            oeis = (any(c["kind"] in ("recurrence", "order") and c.get("stated_from") and "Hardin" in (c.get("by") or "") and R.first(y) == c["stated_from"] for c, y in z)
                    or any(c["kind"] == "order" and y.get("rec") and len(y["rec"]) == c["order"] for c, y in z) or bool(x.get("extend")) and x["extend"]["first_bad"] is None)
            twin = bool((x.get("twin") or {}).get("equal"))
            ck.update(dict(sequences=1, oeis_fact=oeis, second_model=twin, any=oeis or twin))
    C["proved_with_blind_check"] = dict(ck)
    C["table_lines_decided"] = sum(v for k, v in S["table lines"]["formula_verdicts"].items() if k != "undecided")
    W = json.load(open(d / "swarm.json"))
    parts = [W[k]["solved_on"] for k in ("first", "second", "rounds", "no formula") if k in W]
    C["families_solved"] = dict(first_attempt=sum(p.get("attempt 1", 0) for p in parts), total=sum(sum(p.values()) for p in parts))
    (d / "checks.json").write_text(json.dumps(C, indent=1))
    kinds = collections.Counter(("Hardin" if "Hardin" in (e["by"] or "") else e["by"] or "?") for e in E)
    X = dict(formulas=len(E), entries=len({e["id"] for e in E}), hardin=kinds["Hardin"], others=len(E) - kinds["Hardin"], by=dict(kinds), false=sum("correct_recurrence" in e for e in E),
             without_model=sum(not e["modelled"] for e in E), lacks_factor=sum("lacks_factor" in e for e in E), cut_short=sum("cut_short" in e for e in E),
             others_late_start=sum(e["kind"] == "recurrence" and "Hardin" not in e["by"] for e in E), others_bad_gf=sum(e["kind"] == "generating function" and e.get("valid_from") is None for e in E), seen=sum(e["seen_in_listed_terms"] for e in E))
    (d / "errata_summary.json").write_text(json.dumps(X, indent=1))
    print(json.dumps(C), json.dumps(X))


if __name__ == "__main__":
    main(*sys.argv[1:])
