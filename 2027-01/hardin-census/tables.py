"""Columns and rows of Hardin's two-parameter tables T(n,k) as instances of already solved families.

"T(n,k)=Number of nXk 0..2 arrays ..." with "k=3: a(n) = ..." becomes the title "Number of nX3 0..2
arrays ..." with that formula; "n=4:" becomes "Number of 4Xn ...". The terms come from the
"Table starts" block of the entry. Only titles whose skeleton is a solved family are kept.

usage: tables.py OEISDATA CORPUS.json RUN.jsonl[,..] OUT.json"""
import json, math, pathlib, re, sys
import claims as C
import corpus


def variants(t, K):
    """The title with its second parameter k fixed at K, in the spellings Hardin uses."""
    out = []
    base = re.sub(r"(\d+)\.\.\(n\+(\d+)\)\*\(k\+(\d+)\)-1", lambda m: "%s..n*%d+%d" % (m[1], K + int(m[3]), int(m[2]) * (K + int(m[3])) - 1), t)
    base = re.sub(r"(\d+)\.\.n\*k-1", lambda m: "%s..n*%d-1" % (m[1], K), base)
    base = re.sub(r"(\d+)\.\.\(n\+(\d+)\)\*k-1", lambda m: "%s..n*%d+%d" % (m[1], K, int(m[2]) * K - 1), base)
    a = re.sub(r"(?<![A-Za-z])k(?![A-Za-z])", str(K), base)
    a = re.sub(r"(?<=[nX])k(?![A-Za-z])", str(K), a)
    a = re.sub(r"nX(\d)", r"nX\1", a)
    out.append(a)
    b = re.sub(r"\((\d+)\+(\d+)\)", lambda m: str(int(m[1]) + int(m[2])), a)
    if b != a:
        out.append(b)
    return out


def swap(t):
    """Exchange the roles of n and k."""
    return re.sub(r"(?<![A-Za-z])[nk](?![A-Za-z])|(?<![A-Za-z])n(?=Xk)|(?<=X)k(?![A-Za-z])", lambda m: "k" if m[0] == "n" else "n", t)


def table(ex):
    rows, on = [], False
    for l in ex:
        if "Table starts" in l:
            on = True; continue
        if on:
            s = l.strip()
            if not re.fullmatch(r"[.\d\s-]+", s) or not re.search(r"\d", s):
                break
            rows.append([int(x) for x in re.findall(r"-?\d+", s)])
    return rows


def main(root, corp, runs, out):
    solved = {}
    for f in runs.split(","):
        for l in open(f):
            r = json.loads(l)
            if r.get("some") and r.get("code"):
                solved[r["fam"]] = 1
    res, st = [], dict(tables=0, formulas=0, nofam=0, parsed=0, skipped=0, order=0)
    for i in json.load(open(corp))["tables"]:
        e = corpus.read(pathlib.Path(root, "seq", i[:4], i + ".seq"))
        m = re.match(r"T\(n,\s*k\)\s*(?:=|is)\s*(?:the )?(.*)$", e["name"])
        if not m:
            continue
        st["tables"] += 1
        title = m[1][0].upper() + m[1][1:]
        T = table(e["C"] + e["F"] + e["ex"])
        for l in e["F"] + e["C"]:
            q = re.match(r"\s*([kn])\s*=\s*(\d+)\s*:\s*(.+)$", l)
            if not q:
                continue
            st["formulas"] += 1
            K = int(q[2])
            if K < 1:
                continue
            if "order" in q[3]:
                st["order"] += 1
            cand = variants(title if q[1] == "k" else swap(title), K)
            name = next((x for x in cand if C.skeleton(x) in solved), None)
            if name is None:
                st["nofam"] += 1
                continue
            data = [r[K - 1] for r in T if len(r) >= K] if q[1] == "k" else (T[K - 1] if len(T) >= K else [])
            if len(data) < 4:
                st["skipped"] += 1
                continue
            cl, sk = C.extract(dict(off="1", data=[str(x) for x in data], F=["Empirical: " + q[3]], C=[], auth="Hardin"))
            if not cl:
                st["skipped"] += 1
                continue
            st["parsed"] += 1
            g = math.log(max(2, abs(data[-1]))) / (len(data) - 1)
            res.append(dict(id="%s:%s%d" % (i, q[1], K), name=name, off=1, data=[str(x) for x in data], claims=cl, needs_link=False, skipped=sk,
                            growth=round(g, 3), notes=[], ex=[], fam=C.skeleton(name)))
    json.dump(dict(rows=res, tables=[]), open(out, "w"))
    print(st, len({r["id"] for r in res}), "rows/columns from", len({r["id"][:7] for r in res}), "tables")


if __name__ == "__main__":
    main(*sys.argv[1:5])
