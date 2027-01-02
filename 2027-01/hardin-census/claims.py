"""Read OEIS entries and turn their empirical formulas into exact claims the kernel can decide.

Every claim becomes: finitely many values a(n) = v, plus a homogeneous linear recurrence with
constant integer coefficients that holds from some n on. That covers recurrences, rational
generating functions, (quasi-)polynomials in n and sums of integer^n * polynomial(n).
A claim is parsed or rejected; it is never guessed at. Each parsed claim is also run against
the entry's listed terms, which catches parser mistakes as well as mistakes in the entry.
"""
import re
from fractions import Fraction as Fr

WORDS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve".split())}
_NUM = re.compile(r"\b(%s)\b|(\d+)" % "|".join(WORDS), re.I)


class Skip(Exception):
    pass


# ---------- polynomials over Q as tuples, low degree first
def ptrim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)


def padd(a, b, s=1):
    n = max(len(a), len(b))
    return ptrim([(a[i] if i < len(a) else 0) + s * (b[i] if i < len(b) else 0) for i in range(n)])


def pmul(a, b):
    if not a or not b:
        return ()
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return ptrim(r)


def peval(a, x):
    r = Fr(0)
    for c in reversed(a):
        r = r * x + c
    return r


class E:
    """sum over integer bases b of b^n * poly_b(n), plus sum_i lin[i] * a(n-i)."""
    def __init__(s, t=None, lin=None):
        s.t = {b: p for b, p in (t or {}).items() if p}
        s.lin = {i: c for i, c in (lin or {}).items() if c}

    @staticmethod
    def of(v):
        return v if isinstance(v, E) else E({Fr(1): (Fr(v),) if v else ()})

    def const(s):
        if s.lin or any(b != 1 for b in s.t) or len(s.t.get(Fr(1), ())) > 1:
            return None
        return s.t.get(Fr(1), (Fr(0),))[0]

    def __add__(s, o, k=1):
        o = E.of(o)
        t = dict(s.t)
        for b, p in o.t.items():
            t[b] = padd(t.get(b, ()), p, k)
        l = dict(s.lin)
        for i, c in o.lin.items():
            l[i] = l.get(i, 0) + k * c
        return E(t, l)

    __radd__ = __add__
    def __sub__(s, o): return s.__add__(o, -1)
    def __rsub__(s, o): return E.of(o).__add__(s, -1)
    def __neg__(s): return E.of(0).__add__(s, -1)
    def __pos__(s): return s

    def __mul__(s, o):
        o = E.of(o)
        if s.lin and o.lin:
            raise Skip("nonlinear in a()")
        if s.lin or o.lin:
            x, y = (s, o) if s.lin else (o, s)
            c = y.const()
            if c is None:
                raise Skip("coefficient depends on n")
            return E({b: tuple(c * q for q in p) for b, p in x.t.items()}, {i: c * v for i, v in x.lin.items()})
        t = {}
        for b, p in s.t.items():
            for d, q in o.t.items():
                t[b * d] = padd(t.get(b * d, ()), pmul(p, q))
        return E(t)

    __rmul__ = __mul__

    def __truediv__(s, o):
        c = E.of(o).const()
        if not c:
            raise Skip("division by an expression")
        return s * E.of(1 / c)

    def __rtruediv__(s, o): return E.of(o) / s

    def __pow__(s, o):
        o = E.of(o)
        k = o.const()
        if k is not None:
            if k.denominator != 1 or k < 0 or k > 200:
                c = s.const()
                if c and k.denominator == 1 and abs(k) < 200:
                    return E.of(c ** int(k))
                raise Skip("power")
            r = E.of(1)
            for _ in range(int(k)):
                r = r * s
            return r
        c = s.const()
        p = o.t.get(Fr(1), ())
        if not c or o.lin or any(b != 1 for b in o.t) or len(p) != 2 or p[1].denominator != 1 or p[0].denominator != 1:
            raise Skip("power")
        return E({c ** int(p[1]): (c ** int(p[0]),)})

    def __rpow__(s, o): return E.of(o) ** s


class R:
    """rational function in x"""
    def __init__(s, n, d=(Fr(1),)):
        s.n, s.d = ptrim(n), ptrim(d)

    @staticmethod
    def of(v): return v if isinstance(v, R) else R((Fr(v),))
    def __add__(s, o, k=1):
        o = R.of(o)
        if s.d == o.d:
            return R(padd(s.n, o.n, k), s.d)
        return R(padd(pmul(s.n, o.d), pmul(o.n, s.d), k), pmul(s.d, o.d))
    __radd__ = __add__
    def __sub__(s, o): return s.__add__(o, -1)
    def __rsub__(s, o): return R.of(o).__add__(s, -1)
    def __neg__(s): return R(tuple(-c for c in s.n), s.d)
    def __pos__(s): return s
    def __mul__(s, o):
        o = R.of(o)
        return R(pmul(s.n, o.n), pmul(s.d, o.d))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = R.of(o)
        if not o.n:
            raise Skip("division by zero")
        return R(pmul(s.n, o.d), pmul(s.d, o.n))
    def __rtruediv__(s, o): return R.of(o) / s
    def __pow__(s, k):
        if not isinstance(k, (int, Fr)) or Fr(k).denominator != 1 or abs(k) > 60:
            raise Skip("power")
        r = R((Fr(1),))
        for _ in range(abs(int(k))):
            r = r * s
        return r if k >= 0 else 1 / r


class N(int):
    pass


def _prep(t, var):
    t = t.strip().rstrip(".;,: ").strip()
    t = t.replace("^", "**").replace("[", "(").replace("]", ")").replace("{", "(").replace("}", ")").replace("−", "-")
    if not re.fullmatch(r"[0-9%s\s+\-*/().a]*" % var, t) or not t:
        raise Skip("characters")
    if re.search(r"\d\.\d|\.", t):
        raise Skip("decimal")
    t = re.sub(r"(\d)\s*(?=[%s(])" % var, r"\1*", t)
    t = re.sub(r"\)\s*(?=[\d%s(])" % var, r")*", t)
    t = re.sub(r"(?<![a\w])(%s)\s*(?=\()" % var, r"\1*", t)
    t = re.sub(r"\d+", lambda m: "Fr(%s)" % m[0], t)
    t = re.sub(r"a\*?\(", "a(", t)
    if len(t) > 60000:
        raise Skip("too long")
    return t


def parse_n(t):
    def a(arg):
        arg = E.of(arg)
        p = arg.t.get(Fr(1), ())
        if arg.lin or any(b != 1 for b in arg.t) or len(p) != 2 or p[1] != 1 or p[0].denominator != 1 or p[0] >= 0:
            raise Skip("a() argument")
        return E(None, {int(-p[0]): Fr(1)})
    try:
        return E.of(eval(_prep(t, "n"), {"__builtins__": {}}, {"n": E({Fr(1): (Fr(0), Fr(1))}), "a": a, "Fr": Fr}))
    except Skip:
        raise
    except Exception as e:
        raise Skip("syntax: %s" % type(e).__name__)


def parse_x(t):
    try:
        return R.of(eval(_prep(t, "x"), {"__builtins__": {}}, {"x": R((Fr(0), Fr(1))), "Fr": Fr}))
    except Skip:
        raise
    except Exception as e:
        raise Skip("syntax: %s" % type(e).__name__)


# ---------- claims
def _ints(cs):
    if any(Fr(c).denominator != 1 for c in cs):
        raise Skip("non-integer coefficients")
    return [str(int(c)) for c in cs]


def claim_from_E(e, nfrom, off, mod=None):
    if e.lin:
        if mod:
            raise Skip("recurrence with residue")
        if any(len(p) for p in e.t.values()):
            raise Skip("inhomogeneous recurrence")
        d = max(e.lin)
        lo = off + d
        cs = _ints([e.lin.get(i, 0) for i in range(1, d + 1)])
        return dict(kind="recurrence", values=[], rec=cs, **{"from": max(lo, nfrom if nfrom is not None else lo)})
    if not e.t:
        raise Skip("empty")
    m, r = mod or (1, 0)
    n0 = nfrom if nfrom is not None else off
    while n0 % m != r % m:
        n0 += 1
    # annihilator prod (1 - b^m x^m)^(deg+1) acting along the residue class
    poly = (Fr(1),)
    for b, p in e.t.items():
        if b.denominator != 1:
            raise Skip("fractional base")
        for _ in range(len(p)):
            poly = pmul(poly, (Fr(1),) + (Fr(0),) * (m - 1) + (-(b ** m),))
    order = sum(len(p) for p in e.t.values())
    vals = []
    for k in range(order):
        n = n0 + k * m
        v = sum((b ** n) * peval(p, n) for b, p in e.t.items())
        if Fr(v).denominator != 1:
            raise Skip("non-integer value")
        vals.append([n, str(int(v))])
    c = dict(kind="closed form" if m == 1 else "closed form by residue", values=vals, rec=_ints([-x for x in poly[1:]]), **{"from": n0 + order * m})
    if m > 1:
        c["mod"] = [m, r % m]
    return c


def series(f, n):
    num, den = list(f.n), list(f.d)
    k = 0
    while k < len(den) and den[k] == 0:
        k += 1
    if k:
        if any(num[:k]):
            raise Skip("pole at 0")
        num, den = num[k:], den[k:]
    out = []
    for i in range(n):
        v = num[i] if i < len(num) else Fr(0)
        for j in range(1, min(i, len(den) - 1) + 1):
            v -= den[j] * out[i - j]
        out.append(v / den[0])
    return out, num, den


def claim_from_gf(f, off, data):
    L = len(data)
    ser, num, den = series(f, max(len(f.n), off + L) + len(f.d) + 12)
    sh = None
    for s in (0, 1, -1, 2, -2, 3, -3, 4, -4):
        ok = all(0 <= off + i + s < len(ser) and ser[off + i + s] == data[i] for i in range(L))
        if ok:
            sh = s
            break
    shift = sh or 0
    dQ = len(den) - 1
    cs = [-c / den[0] for c in den[1:]]
    start = max(len(num) - shift, off + dQ)          # first n where the pure recurrence applies
    ser, _, _ = series(f, max(start + shift, 0) + 2)
    vals = []
    for n in range(off, start):
        v = ser[n + shift] if n + shift >= 0 else Fr(0)
        if v.denominator != 1:
            raise Skip("non-integer value")
        vals.append([n, str(int(v))])
    c = dict(kind="generating function", values=vals, rec=_ints(cs) if cs else ["0"], **{"from": start})
    if shift:
        c["gf_shift"] = shift
    return c


def check_on_data(c, off, data):
    """None if consistent with the listed terms, else the first bad n."""
    d = {off + i: v for i, v in enumerate(data)}
    for n, v in c["values"]:
        if n in d and d[n] != int(v):
            return n
    cs = [int(x) for x in c["rec"]]
    m, r = c.get("mod", (1, 0))
    for n in range(c["from"], off + len(data)):
        if (n - r) % m == 0 and n - len(cs) >= off:
            if d[n] != sum(x * d[n - i - 1] for i, x in enumerate(cs)):
                return n
    return None


_AUTH = re.compile(r"\s*[-–]?\s*_([^_]+)_,?\s*(\w+ \d+ \d+)?.*$")
_COND = re.compile(r",?\s*(?:for|with|if|when)?\s*(?:all\s+)?n\s*(>=|>|=>)\s*(\d+)\s*\.?")
_MOD = re.compile(r"for n mod (\d+)\s*=\s*(\d+)\s*:", re.I)


_ORDER = re.compile(r"recurrence of order (\d+)\b(?!\s*[,;]\s*(?:even|odd|also))|[\[(](?:same )?(?:linear )?order (\d+)(?: recurrence)?[\])]", re.I)


def split_author(l):
    m = re.search(r"\s*-?\s*\[?_([A-Z][^_]+)_,\s*(\w+ \d+ \d+)", l)
    if m:
        return l[:m.start()].rstrip(" -["), m[1]
    return l, None


def extract(entry, linked=None):
    """(claims, skipped) for one entry dict made by corpus.py"""
    off = int((entry["off"] or "0").split(",")[0])
    data = [int(x) for x in entry["data"]]
    claims, skipped = [], []
    lines = [("F", l) for l in entry["F"]] + [("C", l) for l in entry["C"]]
    if linked:
        lines.append(("link", linked))
    block = None
    split = []
    for where, l in lines:
        parts = re.split(r";\s*(?=(?:a\(n\)\s*=|[gG]\.?\s?[fF]\.?\b))", l) if re.search("empirical", l, re.I) else [l]
        _, w0 = split_author(l)
        for k, q in enumerate(parts):
            split.append((where, q if k == 0 else "Empirical: " + q, w0 if len(parts) > 1 else None))
    for where, l, w0 in split:
        body, who = split_author(l)
        who = who or w0
        opens = re.search(r"\(Start\)", l)
        empirical = re.search(r"empirical|conjecture|apparently", l, re.I)
        if opens:
            block = (who, "conjecture" if empirical else None)
            continue
        inblock = block and block[1]
        author = who or (block and block[0]) or None
        if re.search(r"\(End\)", l):
            block, body = None, re.sub(r"\(End\)", "", body)
        if not (empirical or inblock or where == "link"):
            continue
        if re.search(r"(not|in)correct|is false|wrong|counterexample", l, re.I):
            skipped.append([l[:200], "already marked wrong"])
            continue
        o = _ORDER.search(body)
        if o and not re.search(r"a\(n\)\s*=", body):
            r = int(o[1] or o[2])
            k = list(_COND.finditer(body))
            c = dict(kind="order", order=r, values=[], rec=None, text=l[:400], by=author or ("R. H. Hardin" if "Hardin" in entry["auth"] else None), where=where)
            c["from"] = off + r
            if k:
                c["stated_from"] = int(k[-1][2]) + (1 if k[-1][1] == ">" else 0)
                c["from"] = max(c["from"], c["stated_from"])
            claims.append(c)
            continue
        mod = _MOD.search(body)
        md = (int(mod[1]), int(mod[2])) if mod else None
        par = re.search(r",?\s*(?:for|if|when)\s+n\s+(?:is\s+)?(odd|even)\b\.?", body)
        if par and not md:
            md = (2, int(par[1] == "odd"))
            body = body[:par.start()] + " " + body[par.end():]
        nfrom = None
        cm = list(_COND.finditer(body))
        core = body
        if cm:
            k = cm[-1]
            nfrom = int(k[2]) + (1 if k[1] == ">" else 0)
            core = body[:k.start()] + " " + body[k.end():]
        core = re.sub(r"\s+", " ", core).strip()
        try:
            g = re.search(r"g\.?\s?f\.?\s*(?:is|for [^:]*)?\s*[:=]?\s*(?:[GAfF]\(x\)\s*=)?\s*(.+)$", core, re.I)
            a = re.search(r"\ba\(n\)\s*=\s*(.+)$", core)
            mul = a and re.search(r"(-?\s*\d+)\s*\*\s*$", core[:a.start()])
            if a and re.search(r"[-+*/)^]\s*$", core[:mul.start() if mul else a.start()]):
                raise Skip("left side is not a(n)")
            if a and not (g and g.start() < a.start()):
                t = a[1]
                if mul:
                    t = "(%s)/%s" % (t.strip().rstrip(". "), "(%s)" % mul[1].replace(" ", ""))
                if t.count("=") and not re.search(r"=.*a\(n", t):
                    t = t.split("=")[0]
                c = claim_from_E(parse_n(t), nfrom, off, md)
            elif g:
                if nfrom is not None:
                    raise Skip("generating function with a range")
                c = claim_from_gf(parse_x(g[1]), off, data)
            else:
                raise Skip("no formula for a(n)")
        except Skip as ex:
            skipped.append([l[:200], str(ex)])
            continue
        c["text"] = l if len(l) < 400 else l[:400] + "..."
        c["by"] = author or ("R. H. Hardin" if "Hardin" in entry["auth"] else None)
        c["where"] = where
        if nfrom is not None:
            c["stated_from"] = nfrom
        bad = check_on_data(c, off, data)
        if bad is not None:
            c["fails_listed_data_at"] = bad
        claims.append(c)
    return claims, skipped


def nums(name):
    """Every integer in the name, in order; number words count ("two or three" -> 2, 3)."""
    return [WORDS[m[1].lower()] if m[1] else int(m[2]) for m in _NUM.finditer(name)]


def skeleton(name):
    s = re.sub(r"\s+", " ", name)
    s = _NUM.sub("#", s)
    s = re.sub(r"\s*X\s*", "X", s)
    s = re.sub(r"#(?:(?: |, | or |, or |,)#)+", "#+", s)
    return s.strip()
