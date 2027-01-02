"""Find hidden caps: a model that matches every published term can still hard-code a bound (values up
to 60, a counter cut at 50) that the true count outgrows later. Lists the integer literals of a model
that do not come from the title and are at least LIMIT, and the iteration caps.

usage: caps.py RUN.jsonl,RUN2.jsonl [LIMIT]"""
import ast, json, re, sys
import claims as C


def suspects(code, names, limit=13):
    """Literals >= limit that are in no title of the family. None if the code does not parse."""
    try:
        t = ast.parse(code)
    except SyntaxError:
        return None
    known = {x for n in names for x in C.nums(n)}
    out = set()
    for x in ast.walk(t):
        if isinstance(x, ast.Constant) and isinstance(x.value, int) and not isinstance(x.value, bool) and abs(x.value) >= limit and x.value not in known:
            out.add(x.value)
        if isinstance(x, ast.Constant) and isinstance(x.value, float) and x.value != float("inf"):
            out.add(x.value)
        if isinstance(x, ast.BinOp) and isinstance(x.op, ast.Pow) and isinstance(x.left, ast.Constant) and isinstance(x.right, ast.Constant):
            out.add("%s**%s" % (x.left.value, x.right.value))
    return sorted(out, key=str)


if __name__ == "__main__":
    lim = int(sys.argv[2]) if len(sys.argv) > 2 else 13
    for f in sys.argv[1].split(","):
        for l in open(f):
            r = json.loads(l)
            if r.get("code") and r.get("some"):
                s = suspects(r["code"], [r["fam"]], lim)
                if s:
                    print(r["fid"], r["size"], s, r["fam"][:100])
