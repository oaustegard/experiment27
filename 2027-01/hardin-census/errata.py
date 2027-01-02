"""List the formulas that are wrong as printed, each with a proved correction where a model exists.

usage: errata.py CORPUS.json RESULTS.jsonl,... OUT.json"""
import json, sys
from fractions import Fraction
import fullrun as F


def poly(c):
    """Coefficients from x^0 up -> text."""
    s = ""
    for i, a in enumerate(c):
        if a:
            m = "" if i == 0 else "x" if i == 1 else "x^%d" % i
            t = str(abs(a)) if not m else m if abs(a) == 1 else "%d*%s" % (abs(a), m)
            s += (" - " if a < 0 else " + ") + t if s else ("-" if a < 0 else "") + t
    return s or "0"


def gf(rec, n0, off, data):
    """Generating function with a(n) at x^n, from a recurrence valid from n0 and the listed terms."""
    den = [1] + [-int(c) for c in rec]
    a = {off + i: int(v) for i, v in enumerate(data)}
    top = max(n0 - 1, off)
    if top not in a:
        return None
    num = [sum(den[j] * a.get(n - j, 0) for j in range(min(n, len(rec)) + 1)) for n in range(top + 1)]
    return "(%s) / (%s)" % (poly(num), poly(den))


def factor(c, off, data):
    """The constant k with listed term = k * formula for every listed n, or None."""
    a = {int(n): Fraction(v) for n, v in c["values"]}
    rec = [Fraction(v) for v in c["rec"]]
    for n in range(c["from"], off + len(data)):
        if all(n - j in a for j in range(1, len(rec) + 1)):
            a[n] = sum(v * a[n - j] for j, v in enumerate(rec, 1))
    z = [(a.get(off + i, 0), int(v)) for i, v in enumerate(data)]
    k = {v / u for u, v in z if u}
    return k.pop() if len(k) == 1 and all(u or not v for u, v in z) else None


def rec_text(rec):
    s = ""
    for i, c in enumerate(map(int, rec), 1):
        if c:
            t = ("" if abs(c) == 1 else "%d*" % abs(c)) + "a(n-%d)" % i
            s += (" - " if c < 0 else " + ") + t if s else ("-" if c < 0 else "") + t
    return "a(n) = " + (s or "0")


def main(corp, results, out):
    res, rows = F.best(results), []
    for r in json.load(open(corp))["rows"]:
        x = res.get(r["id"])
        ok = x is not None and x["status"] == "match" and len(x["claims"]) == len(r["claims"])
        last = r["off"] + len(r["data"]) - 1
        for c, y in zip(r["claims"], x["claims"] if ok else [None] * len(r["claims"])):
            if (y and y["verdict"] != "refuted") or (not y and c.get("fails_listed_data_at") is None):
                continue
            e = dict(id=r["id"], title=r["name"], by=c.get("by"), kind=c["kind"], formula=c["text"], modelled=bool(y), last_listed=last,
                     fails_at=y.get("n") if y else c["fails_listed_data_at"])
            e["seen_in_listed_terms"] = c.get("fails_listed_data_at") is not None
            if y:
                h, tr = y.get("holds_from"), x.get("true_recurrence")
                e["valid_from"] = h
                if h is not None:
                    e["what"] = "true only from n = %d on" % h
                elif tr:
                    e["what"] = "fails for infinitely many n"
                    e["correct_recurrence"] = rec_text(tr["rec"]); e["correct_from"] = tr["from"]; e["correct_order"] = len(tr["rec"])
                    if c["kind"] == "recurrence" and len(tr["rec"]) > len(c["rec"]) and list(map(int, tr["rec"][:len(c["rec"])])) == list(map(int, c["rec"])):
                        k = sum(int(v) != 0 for v in tr["rec"][len(c["rec"]):])
                        e["what"] += ", because the printed line lacks the last " + ("term" if k == 1 else "%d terms" % k)
                        e["cut_short"] = k
                    if c["kind"] == "generating function":
                        e["correct_gf"] = gf(tr["rec"], tr["from"], r["off"], r["data"])
            else:
                e["what"] = "contradicts the listed term for n = %d" % e["fails_at"]
            k = factor(c, r["off"], r["data"]) if c["kind"] == "generating function" else None
            if k not in (None, 1):
                e["what"] = "too small by a factor of %s" % k
                e["lacks_factor"] = str(k)
            rows.append(e)
    json.dump(rows, open(out, "w"), indent=1)
    for e in rows:
        print(e["id"], "|", e["by"], "|", e["kind"], "|", e["what"], "|", e.get("correct_gf") or e.get("correct_recurrence") or "")


if __name__ == "__main__":
    main(*sys.argv[1:4])
