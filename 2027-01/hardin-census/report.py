"""Final numbers and the per-sequence result table.

usage: report.py CORPUS.json TABLES.json PRIOR.json OUT_DIR RESULTS.jsonl,... [TABLE_RESULTS.jsonl,...]

Statuses per sequence: proved (every parsed formula holds as stated), range (true only from a later n
than stated), false (some formula fails for infinitely many n), undecided, no model.

`starts` compares the first n from which a proved recurrence holds with the "for n>k" that Hardin
printed: the workers never saw the formulas, so each match is a prediction. `pinned` counts sequences where
a proved formula of Hardin's plus the listed terms (all matched) determine every term, so the model counts
what his formula generates, which he had fitted to more terms than are listed. `found` counts entries whose
formula claims.py cannot read, or that have none, for which a recurrence was found and proved."""
import collections, csv, json, pathlib, sys
import fullrun as F


def verdict(c):
    if c["verdict"] == "proved":
        return "proved"
    if c["verdict"] != "refuted":
        return "undecided"
    h = c.get("holds_from")
    return "range" if isinstance(h, int) else "false" if h is None and "holds_from" in c else "refuted"


def once(claims):
    """True per claim, except a bare "recurrence of order r (see link)" whose linked recurrence is also in the list: one formula."""
    link = any(c.get("where") == "link" for c in claims)
    return [not (link and c["kind"] == "order") for c in claims]


def table(rows, res):
    out = []
    for r in rows:
        x = res.get(r["id"])
        v = [verdict(c) for c in x["claims"]] if x and x["status"] == "match" else []
        st = ("no model" if x is None else "unchecked: " + x["status"] if x["status"] != "match" else "no formula read" if not v else
              "false" if "false" in v else "refuted" if "refuted" in v else "range" if "range" in v else "undecided" if "undecided" in v else "proved")
        out.append((r, x, v, st))
    return out


def first(y):
    """The first n from which a claimed recurrence is true, or None."""
    return y.get("valid_from") if y["verdict"] == "proved" else y.get("holds_from")


def main(corp, tabs, prior, outdir, results, tres=""):
    out = pathlib.Path(outdir); out.mkdir(exist_ok=True)
    P = json.load(open(prior)); done = set().union(*(P[k] for k in ("P", "first", "oeis", "repos")))     # isitsolved.com; proofs cited in the OEIS entry; GitHub
    C = json.load(open(corp))["rows"]
    S = {}
    for label, rows, files in (("sequences", C, results), ("table lines", json.load(open(tabs))["rows"], tres)):
        if not files:
            continue
        T = table(rows, F.best(files))
        cs, cv, kinds = collections.Counter(), collections.Counter(), collections.defaultdict(collections.Counter)
        ext = [0, 0, 0]; twin = [0, 0, 0]; pinned = 0; starts = collections.Counter(); orders = collections.Counter(); found = {}; fixes = {}
        with open(out / (label.replace(" ", "_") + ".csv"), "w", newline="") as f:
            w = csv.writer(f); w.writerow("id status formulas verdicts listed_terms_matched states merged_states title".split())
            for r, x, v, st in T:
                cs[st] += 1; one = once(r["claims"]); cv.update(q for q, o in zip(v, one) if o)
                if v:
                    for c, q, o in zip(r["claims"], v, one):
                        kinds[c["kind"]][q] += o
                    seen = set()
                    for c, y in zip(r["claims"], x["claims"]):
                        if c["kind"] in ("recurrence", "order") and c.get("stated_from") and "Hardin" in (c.get("by") or "") and first(y) is not None and c["stated_from"] not in seen:
                            seen.add(c["stated_from"])
                            d = first(y) - c["stated_from"]
                            starts["same" if d == 0 else "earlier" if d < 0 else "later"] += 1
                        if c["kind"] == "order" and y["verdict"] == "proved" and y.get("rec"):
                            d = len(y["rec"]) - c["order"]
                            orders["same" if d == 0 else "smaller"] += 1
                    last = r["off"] + len(r["data"]) - 1
                    pinned += any(c["kind"] != "order" and c.get("rec") and not c.get("mod") and "Hardin" in (c.get("by") or "") and y["verdict"] == "proved"
                                  and last >= (y.get("valid_from") or c["from"]) - 1 for c, y in zip(r["claims"], x["claims"]))
                if x and x["status"] == "match":
                    tr = x.get("true_recurrence")
                    if tr:
                        (fixes if r["claims"] else found)[r["id"]] = tr
                    e = x.get("extend")
                    if e:
                        ext[0] += 1; ext[1] += e["terms"]; ext[2] += e["first_bad"] is not None
                    w2 = x.get("twin")
                    if w2:                       # a second model that misses a listed term is discarded, like any worker's model
                        miss = not w2["equal"] and w2["first_bad"] is not None and w2["first_bad"] <= r["off"] + len(r["data"]) - 1
                        twin[0] += not miss; twin[1] += bool(w2["equal"]); twin[2] += miss
                w.writerow([r["id"], st, len(r["claims"]), " ".join(v), x.get("matched") if x else "", x.get("raw") if x else "", x.get("N") if x else "", r["name"]])
        ok = [(r, st) for r, x, v, st in T if x and x["status"] == "match"]
        S[label] = dict(total=len(T), with_formula=sum(bool(r["claims"]) for r in rows), formulas=sum(sum(once(r["claims"])) for r in rows), status=dict(cs), formula_verdicts=dict(cv),
                        kinds={k: dict(v) for k, v in kinds.items()}, modelled=len(ok), families=len({r["fam"] for r, _ in ok}),
                        held_out=dict(sequences=ext[0], terms=ext[1], failures=ext[2]), twin=dict(compared=twin[0], equal=twin[1], second_model_misses_a_listed_term=twin[2]), starts=dict(starts), orders=dict(orders),
                        pinned=pinned, found=len(found), shifted_gf=sum(bool(c.get("gf_shift")) for r, x, v, st in T if v for c in r["claims"]))
        (out / (label.replace(" ", "_") + "_new_recurrences.json")).write_text(json.dumps(dict(no_formula_before=found, where_a_formula_is_wrong=fixes), separators=(",", ":")))
        if label == "sequences":
            good = {r["id"] for r, st in ok if st in ("proved", "range", "false")}
            S[label]["prior"] = dict(known=len(done), in_corpus=len(done & {r["id"] for r in rows}), also_decided_here=len(done & good), new_here=len(good - done),
                                     isitsolved=len(set(P["P"]) & good), cited_in_entry=len(set(P["oeis"]) & good))
    (out / "summary.json").write_text(json.dumps(S, indent=1))
    print(json.dumps(S, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:])
