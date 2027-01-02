"""Build the target corpus from a checkout of github.com/oeis/oeisdata.
usage: corpus.py OEISDATA LINKED_DIR OUT.json"""
import json, pathlib, re, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import claims as C


def read(p):
    L = p.read_text(errors="replace").splitlines()
    g = lambda *k: [l[11:] for l in L if l[:2] in k]
    return dict(id=p.stem, name=" ".join(g("%N")).strip(), data=[x for x in ",".join(s.strip() for s in g("%S", "%T", "%U")).replace(" ", "").split(",") if x],
                off=(g("%O") or ["0"])[0], auth=(g("%A") or [""])[0], F=g("%F"), C=g("%C"), ex=g("%e"))


def main(root, linked, out):
    rows, tables = [], []
    for p in sorted(pathlib.Path(root, "seq").rglob("*.seq")):
        t = p.read_text(errors="replace")
        if "Hardin" not in t or not re.search("empirical|conjecture", t, re.I):
            continue
        e = read(p)
        if "Hardin" not in e["auth"]:
            continue
        if re.match(r"T\(n,\s*k\)", e["name"]):
            tables.append(e["id"]); continue
        f = pathlib.Path(linked, "a%s.txt" % e["id"][1:])
        needs = any("see link above" in l for l in e["F"] + e["C"])
        cl, sk = C.extract(e, f.read_text(errors="replace") if needs and f.exists() else None)
        data = [int(x) for x in e["data"]]
        k = max(1, len(data) - 1)
        growth = math.log(max(2, abs(data[-1]))) / k
        notes = [l for l in e["C"] if not re.search("empirical|conjecture", l, re.I)][:4]
        rows.append(dict(id=e["id"], name=e["name"], off=int(e["off"].split(",")[0]), data=e["data"], claims=cl,
                         needs_link=needs and not f.exists(), skipped=sk, growth=round(growth, 3), notes=notes, ex=e["ex"][:14], fam=C.skeleton(e["name"])))
    json.dump(dict(rows=rows, tables=tables), open(out, "w"))
    print(len(rows), "sequences,", sum(bool(r["claims"]) for r in rows), "with a parsed claim,", sum(len(r["claims"]) for r in rows), "claims,",
          len({r["fam"] for r in rows}), "families;", len(tables), "tables set aside")


if __name__ == "__main__":
    main(*sys.argv[1:4])
