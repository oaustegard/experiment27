"""Second decision procedure: a(n) counts integer points of sets with a fixed number of variables and
linear constraints in which n is a parameter (arrays with values 0..n or -n..n).

The barvinok library (through its iscc calculator) returns the count as an exact piecewise
quasi-polynomial in n. This module evaluates that answer and derives, from its text, a threshold T,
a period L and a degree D such that for n >= T the count is a polynomial of degree <= D on every
residue class mod L. A claimed recurrence of order d then holds for all n as soon as it holds on
every n from its start to T + d + L*(D+1): the residual is a quasi-polynomial with too many zeros.
Nothing is assumed about the output beyond its grammar; anything unexpected raises.
"""
import os, re, subprocess
from fractions import Fraction as Fr
from math import gcd

from kernel import ModelError, Budget

ISCC = os.environ.get("ISCC") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "barv/bin/iscc")


def lattice(variables, constraints, scale=(1, 1)):
    """a(n) = p/q times the number of integer points (variables) satisfying the constraints."""
    return dict(lattice=[(1, _vars(variables), constraints)], scale=(int(scale[0]), int(scale[1])))


def lattice_sum(parts, scale=(1, 1)):
    """a(n) = p/q * sum of weight * #points over parts [(weight, variables, constraints), ...]."""
    return dict(lattice=[(int(w), _vars(v), c) for w, v, c in parts], scale=(int(scale[0]), int(scale[1])))


def _vars(v):
    v = [x.strip() for x in v.split(",")] if isinstance(v, str) else list(v)
    v = [x for x in v if x]
    if not v or len(set(v)) != len(v) or any(not re.fullmatch(r"[a-z]\w*", x) or x == "n" for x in v):
        raise ModelError("variable names must be distinct identifiers other than n")
    return v


# ---------------------------------------------------------------- parsing iscc output
_TOK = re.compile(r"\s*(?:(\d+)|(floor|exists|and|or|mod|not|true|false|[a-z]\w*)|(<=|>=|!=|[-+*/^()<>=:;,]))")


def _tokens(s):
    out, i = [], 0
    s = s.rstrip()
    while i < len(s):
        m = _TOK.match(s, i)
        if not m:
            raise ModelError("cannot read iscc output near %r" % s[i:i + 30])
        out.append(int(m[1]) if m[1] else (m[2] or m[3]))
        i = m.end()
    return out


class _P:
    """Recursive descent over expressions and conditions. Nodes:
    ("c", Fr) ("n",) ("+", [..]) ("*", [..]) ("^", a, k) ("fl", a) for floor(a)
    conditions: ("cmp", op, a, b) ("and", [..]) ("or", [..]) ("not", c) ("T",) ("F",)"""

    def __init__(s, toks):
        s.t, s.i = toks, 0

    def peek(s):
        return s.t[s.i] if s.i < len(s.t) else None

    def next(s, want=None):
        v = s.peek()
        if want is not None and v != want:
            raise ModelError("iscc output: expected %r, got %r" % (want, v))
        s.i += 1
        return v

    def expr(s, env):
        neg = False
        if s.peek() in ("-", "+"):
            neg = s.next() == "-"
        terms = [s.term(env)]
        if neg:
            terms[0] = ("*", [("c", Fr(-1)), terms[0]])
        while s.peek() in ("+", "-"):
            op = s.next()
            t = s.term(env)
            terms.append(t if op == "+" else ("*", [("c", Fr(-1)), t]))
        return terms[0] if len(terms) == 1 else ("+", terms)

    def term(s, env):
        f = [s.factor(env)]
        while True:
            p = s.peek()
            if p == "*":
                s.next(); f.append(s.factor(env))
            elif p == "/":
                s.next(); k = s.next()
                if not isinstance(k, int) or not k:
                    raise ModelError("iscc output: division")
                f.append(("c", Fr(1, k)))
            elif p == "(" or isinstance(p, str) and (p in env or p in ("n", "floor")):   # juxtaposition: 2e0
                f.append(s.factor(env))
            elif p == "mod":
                s.next(); k = s.next()
                if not isinstance(k, int) or not k:
                    raise ModelError("iscc output: mod")
                a = f[0] if len(f) == 1 else ("*", f)
                f = [("+", [a, ("*", [("c", Fr(-k)), ("fl", ("*", [("c", Fr(1, k)), a]))])])]
            else:
                break
        return f[0] if len(f) == 1 else ("*", f)

    def factor(s, env):
        v = s.next()
        if isinstance(v, int):
            r = ("c", Fr(v))
        elif v == "(":
            r = s.expr(env); s.next(")")
        elif v == "floor":
            s.next("("); r = ("fl", s.expr(env)); s.next(")")
        elif v == "n":
            r = ("n",)
        elif isinstance(v, str) and v in env:
            r = env[v]
        elif v == "-":
            r = ("*", [("c", Fr(-1)), s.factor(env)])
        else:
            raise ModelError("iscc output: unexpected %r" % (v,))
        if s.peek() == "^":
            s.next(); k = s.next()
            if not isinstance(k, int):
                raise ModelError("iscc output: power")
            r = ("^", r, k)
        return r

    def cond(s, env):
        c = [s.conj(env)]
        while s.peek() == "or":
            s.next(); c.append(s.conj(env))
        return c[0] if len(c) == 1 else ("or", c)

    def conj(s, env):
        c = [s.atom(env)]
        while s.peek() == "and":
            s.next(); c.append(s.atom(env))
        return c[0] if len(c) == 1 else ("and", c)

    def atom(s, env):
        p = s.peek()
        if p == "not":
            s.next(); return ("not", s.atom(env))
        if p == "true":
            s.next(); return ("T",)
        if p == "false":
            s.next(); return ("F",)
        if p == "exists":
            s.next(); s.next("(")
            e2 = dict(env)
            while True:
                name = s.next()
                if s.peek() != "=":
                    raise ModelError("iscc output: exists without a definition")
                s.next("=")
                e2[name] = s.expr(e2)
                if s.peek() != ",":
                    break
                s.next()
            s.next(":")
            c = s.cond(e2); s.next(")")
            return c
        if p == "(":
            j = s.i
            try:
                s.next(); c = s.cond(env); s.next(")")
                if s.peek() in (None, "and", "or", ")"):
                    return c
            except ModelError:
                pass
            s.i = j
        a = s.expr(env)
        c = []
        while s.peek() in ("<", ">", "<=", ">=", "=", "!="):
            op = s.next(); b = s.expr(env)
            c.append(("cmp", op, a, b)); a = b
        if not c:
            raise ModelError("iscc output: condition without comparison")
        return c[0] if len(c) == 1 else ("and", c)


def ev(e, n):
    k = e[0]
    if k == "c": return e[1]
    if k == "n": return n
    if k == "+": return sum(ev(x, n) for x in e[1])
    if k == "*":
        r = 1
        for x in e[1]:
            r = r * ev(x, n)
        return r
    if k == "^": return ev(e[1], n) ** e[2]
    return Fr(ev(e[1], n)).__floor__()


def holds(c, n):
    k = c[0]
    if k == "T": return True
    if k == "F": return False
    if k == "and": return all(holds(x, n) for x in c[1])
    if k == "or": return any(holds(x, n) for x in c[1])
    if k == "not": return not holds(c[1], n)
    a, b = ev(c[2], n), ev(c[3], n)
    return {"<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b, "=": a == b, "!=": a != b}[c[1]]


def _lcm(a, b):
    return a * b // gcd(a, b)


def linear(e):
    """(s, b, d, p) with e(n) = s*n + r(n), |r| <= b, r periodic mod p, and e(n) in Z/d for all n.
    Raises when e is not of that form."""
    k = e[0]
    if k == "c": return Fr(0), abs(e[1]), e[1].denominator, 1
    if k == "n": return Fr(1), Fr(0), 1, 1
    if k == "+":
        s, b, d, p = Fr(0), Fr(0), 1, 1
        for x in e[1]:
            s2, b2, d2, p2 = linear(x)
            s, b, d, p = s + s2, b + b2, _lcm(d, d2), _lcm(p, p2)
        return s, b, d, p
    if k == "*":
        c, rest = Fr(1), []
        for x in e[1]:
            if x[0] == "c":
                c *= x[1]
            else:
                rest.append(linear(x))
        if len(rest) > 1:
            raise ModelError("nonlinear condition in iscc output")
        if not rest:
            return Fr(0), abs(c), c.denominator, 1
        s, b, d, p = rest[0]
        return s * c, b * abs(c), d * c.denominator, p
    if k == "fl":
        # with q a multiple of p and of the denominator of s, n -> n+q adds the integer s*q inside
        s, b, d, p = linear(e[1])
        return s, b + 1, 1, _lcm(p, s.denominator)
    raise ModelError("nonlinear condition in iscc output")


def period_degree(e):
    """(period, degree): e(n) is a polynomial of degree <= degree on every class mod period."""
    k = e[0]
    if k == "c": return 1, 0
    if k == "n": return 1, 1
    if k == "fl": return linear(e)[3], 1
    if k == "^":
        p, d = period_degree(e[1]); return p, d * e[2]
    L, D = 1, 0
    for x in e[1]:
        p, d = period_degree(x)
        L = _lcm(L, p)
        D = max(D, d) if k == "+" else D + d
    return L, D


def cond_bounds(c):
    """(threshold, period): for n >= threshold the truth of c depends only on n mod period."""
    if c[0] in ("T", "F"): return 0, 1
    if c[0] in ("and", "or"):
        t, p = 0, 1
        for x in c[1]:
            t2, p2 = cond_bounds(x); t, p = max(t, t2), _lcm(p, p2)
        return t, p
    if c[0] == "not": return cond_bounds(c[1])
    s, b, d, p = linear(("+", [c[2], ("*", [("c", Fr(-1)), c[3]])]))
    if s == 0:
        return 0, p
    return (b / abs(s)).__floor__() + 1, 1


def parse_pw(line):
    m = re.fullmatch(r"\s*(?:\[n\]\s*->\s*)?\{\s*(.*?)\s*\}\s*", line, re.S)
    if not m:
        raise ModelError("iscc said: %s" % line[:200])
    body, pieces = m[1], []
    if body == "":
        return pieces
    if re.search(r"max\(|min\(|infty|NaN", body):
        raise ModelError("the set is not finite: %s" % body[:120])
    for part in _split(body):
        i = _colon(part)
        e, c = (part, None) if i < 0 else (part[:i], part[i + 1:])
        p = _P(_tokens(e)); x = p.expr({})
        if p.peek() is not None:
            raise ModelError("iscc output: trailing %r" % (p.peek(),))
        cc = ("T",)
        if c is not None:
            p = _P(_tokens(c)); cc = p.cond({})
            if p.peek() is not None:
                raise ModelError("iscc output: trailing %r" % (p.peek(),))
        pieces.append((x, cc))
    return pieces


def _split(s):
    out, d, cur = [], 0, ""
    for ch in s:
        d += (ch == "(") - (ch == ")")
        if ch == ";" and d == 0:
            out.append(cur); cur = ""
        else:
            cur += ch
    return out + [cur]


def _colon(s):
    d = 0
    for i, ch in enumerate(s):
        d += (ch == "(") - (ch == ")")
        if ch == ":" and d == 0:
            return i
    return -1


class LatticeCount:
    """Same interface as kernel.Chain."""
    raw_states = 0

    def __init__(self, model, seconds=60.0, **_):
        self.num, self.den = model["scale"]
        self.shift = 0
        src = ""
        for w, v, c in model["lattice"]:
            if not isinstance(c, str) or not re.fullmatch(r"[\w\s+\-*/()<>=!,:%]*", c) or re.search(r"\b(card|source|print|write|read)\b", c):
                raise ModelError("constraints must be one isl condition string")
            src += "card [n] -> { [%s] : n >= 0 and (%s) };\n" % (", ".join(v), c)
        try:
            p = subprocess.run([ISCC], input=src, capture_output=True, text=True, timeout=seconds)
        except subprocess.TimeoutExpired:
            raise Budget("barvinok ran longer than %d s" % seconds)
        lines = [l for l in p.stdout.splitlines() if l.strip()]
        if p.returncode or len(lines) != len(model["lattice"]) or re.search("error|syntax|unknown|expect", p.stderr, re.I):
            raise ModelError("isl rejected the constraints: %s" % (p.stderr.strip().replace("\n", " ")[:300] or p.stdout[:200]))
        self.text = lines
        self.parts = [(w, parse_pw(l)) for (w, _, _), l in zip(model["lattice"], lines)]
        T, L, D = 0, 1, 0
        for _, pieces in self.parts:
            for x, c in pieces:
                t, p1 = cond_bounds(c); p2, d = period_degree(x)
                T, L, D = max(T, t), _lcm(L, _lcm(p1, p2)), max(D, d)
        self.T, self.L, self.D = T, L, D
        self.N = L * (D + 1)
        if self.N + T > 200000:
            raise Budget("the count has period %d, too long to check" % L)
        self.cache = {}

    def a(self, n):
        if n < 0:
            return None
        if n not in self.cache:
            tot = Fr(0)
            for w, pieces in self.parts:
                vals = {ev(x, n) for x, c in pieces if holds(c, n)}
                if len(vals) > 1:
                    raise ModelError("overlapping pieces disagree")
                tot += w * sum(vals)
            tot = Fr(tot) * self.num / self.den
            if tot.denominator != 1:
                raise ModelError("the count for n=%d is not an integer after scaling" % n)
            self.cache[n] = int(tot)
        return self.cache[n]

    def stream(self, n0, n1):
        for n in range(max(n0, 0), n1 + 1):
            yield n, self.a(n)

    def decide_recurrence(self, coefs, n_from, modulus=1, residue=0):
        d = len(coefs)
        if n_from - d < 0:
            raise ModelError("the claim refers to a(%d)" % (n_from - d))
        nz = [(i + 1, c) for i, c in enumerate(coefs) if c]
        end = max(n_from, self.T + d) + _lcm(self.L, modulus) * (self.D + 1)
        for n in range(n_from, end + 1):
            if (n - residue) % modulus == 0 and self.a(n) != sum(c * self.a(n - i) for i, c in nz):
                return "refuted", n
        return "proved", "quasi-polynomial: threshold %d, period %d, degree %d" % (self.T, self.L, self.D)

    def same_as(self, other, off):
        end = max(self.T, other.T, off) + _lcm(self.L, other.L) * (max(self.D, other.D) + 1)
        return next((n for n in range(off, end + 1) if self.a(n) != other.a(n)), None)
