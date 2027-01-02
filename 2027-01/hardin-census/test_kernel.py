"""Kernel tests: brute-force agreement, true claims proved, corrupted claims refuted."""
import itertools, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kernel as K
import lattice as Lt
import claims as C


def brute(rows, W, vals, ok):
    return sum(ok([c[i * W:(i + 1) * W] for i in range(rows)]) for c in itertools.product(vals, repeat=rows * W))


def king(A, i, j):
    return [A[x][y] for x in range(i - 1, i + 2) for y in range(j - 1, j + 2)
            if (x, y) != (i, j) and 0 <= x < len(A) and 0 <= y < len(A[0])]


def test_grid_king():
    S = {0, 1, 3}
    ok = lambda A: all(sum(v == A[i][j] for v in king(A, i, j)) in S for i in range(len(A)) for j in range(len(A[0]))) and A[0][0] == 0
    NB = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)]
    for W in (1, 2, 3, 4):
        m = K.grid(W, (0, 1), check=lambda aux, g, j: aux if sum(g(a, b) == g(0, 0) for a, b in NB) in S else None,
                   place=lambda aux, g, j, v: None if (j == 0 and g(-1, 0) is None and v) else aux)
        c = K.Chain(m)
        for n in range(1, 5 if W < 4 else 4):
            assert c.a(n) == brute(n, W, (0, 1), ok), (W, n)


def test_far_window_and_aux():
    # 2 above, 1 below, 2 right; exactly two violations; no top-left condition
    def cells(A):
        n, W = len(A), len(A[0]); bad = 0
        for i in range(n):
            for j in range(W):
                s = sum(A[x][y] for x, y in ((i - 2, j), (i + 1, j + 2), (i, j - 1)) if 0 <= x < n and 0 <= y < W)
                bad += s == A[i][j]
        return bad == 2
    def chk(aux, g, j):
        s = sum(g(a, b) or 0 for a, b in ((-2, 0), (1, 2), (0, -1)))
        aux += s == g(0, 0)
        return aux if aux <= 2 else None
    for W, V, top in ((1, (0, 1, 2), 9), (2, (0, 1, 2), 5), (3, (0, 1), 6), (4, (0, 1), 5)):
        c = K.Chain(K.grid(W, V, check=chk, up=2, down=1, left=1, right=2, final=lambda a: a == 2))
        for n in range(1, top):
            assert c.a(n) == brute(n, W, V, cells), (W, n)


def test_wide_right_last_column():
    # right=2 with W=1,2,3 exercises the catch-up of checks at the row end, down=0
    for W in (1, 2, 3):
        ok = lambda A: all((A[i][j] + (A[i][j + 1] if j + 1 < len(A[0]) else 0) + (A[i][j + 2] if j + 2 < len(A[0]) else 0)
                            + (A[i - 1][j] if i else 0)) % 3 != 1 for i in range(len(A)) for j in range(len(A[0])))
        c = K.Chain(K.grid(W, (0, 1, 2), up=1, down=0, left=0, right=2,
                           check=lambda aux, g, j: aux if ((g(0, 0) + (g(0, 1) or 0) + (g(0, 2) or 0) + (g(-1, 0) or 0)) % 3 != 1) else None))
        for n in range(1, 4):
            assert c.a(n) == brute(n, W, (0, 1, 2), ok)


def test_window_errors():
    for kw in (dict(check=lambda a, g, j: a if g(1, 0) != 5 else None, down=0),
               dict(check=lambda a, g, j: a if g(0, 2) != 5 else None, right=1),
               dict(place=lambda a, g, j, v: a if g(0, 1) != 5 else None)):
        try:
            K.Chain(K.grid(3, (0, 1), **kw))
        except K.ModelError:
            continue
        raise AssertionError("window error not raised: %s" % list(kw))


def test_row_end_lex():
    # rows and columns lexicographically nondecreasing, 0..1
    def ok(A):
        cols = list(zip(*A))
        return all(A[i] <= A[i + 1] for i in range(len(A) - 1)) and all(cols[j] <= cols[j + 1] for j in range(len(cols) - 1))
    for W in (1, 2, 3, 4):
        def rend(aux, g):
            row = tuple(g(0, k - W + 1) for k in range(W)); prev = tuple(g(-1, k - W + 1) for k in range(W))
            if prev[0] is not None and row < prev:
                return None
            new = []
            for k in range(W - 1):
                t = aux[k] or row[k] < row[k + 1]
                if not aux[k] and row[k] > row[k + 1]:
                    return None
                new.append(t)
            return tuple(new)
        c = K.Chain(K.grid(W, (0, 1), up=1, down=0, row_end=rend, aux0=(False,) * (W - 1)))
        for n in range(1, 5):
            assert c.a(n) == brute(n, W, (0, 1), ok), (W, n)


def test_distinct():
    # distinct images: labels max(x_i, x_{i+1}) of binary words of length n+1
    m = K.automaton(None, lambda s, j: [(None, v) for v in (0, 1)] if s is None else [(max(s, v), v) for v in (0, 1)],
                    lambda s: 1, shift=1, distinct=True)
    c = K.Chain(m)
    for n in range(1, 9):
        im = {tuple(max(w[i], w[i + 1]) for i in range(n)) for w in itertools.product((0, 1), repeat=n + 1)}
        assert c.a(n) == len(im)


def fib():
    return K.Chain(K.automaton(0, lambda s, j: [0, 1] if s == 0 else [0], lambda s: 1))


def test_decide():
    F = dict(values=[], rec=["1", "1"], **{"from": 2})
    assert K.decide(fib(), F)[0] == "proved"
    assert K.decide(fib(), dict(F, rec=["1", "2"]))[:2] == ("refuted", 2)
    # (x^2-x-1)(x-5): true but not minimal; off-by-one start values
    assert K.decide(fib(), dict(values=[], rec=["6", "-4", "-5"], **{"from": 3}))[0] == "proved"
    assert K.decide(fib(), dict(values=[[3, "5"], [4, "9"]], rec=["1", "1"], **{"from": 5}))[:2] == ("refuted", 4)


def test_late_failure():
    """A recurrence that holds for a long time and then breaks must be refuted at the break."""
    L = 60
    step = lambda s, j: [min(s + 1, L)]
    c = K.Chain(K.automaton(0, step, lambda s: 2 if s == L else 1))      # 1,1,...,1,2,2,...
    v = K.decide(c, dict(values=[], rec=["1"], **{"from": 1}))
    assert v[:2] == ("refuted", L)
    v = K.decide(c, dict(values=[], rec=["1"], **{"from": L + 1}))
    assert v[0] == "proved"
    # the same break hidden from the start state by multiplicity: needs the Cayley-Hamilton branch
    step2 = lambda s, j: [("dead", s[1] + 1 if s[1] < 5 else 5)] if s[0] == "dead" else [("a", 0), ("dead", 0)]
    c = K.Chain(K.automaton(("a", 0), step2, lambda s: 1))
    assert [c.a(n) for n in range(5)] == [1, 2, 3, 4, 5]
    assert K.decide(c, dict(values=[], rec=["2", "-1"], **{"from": 2}))[0] == "proved"


def test_residues():
    # a(n) = n for even n, 7 for odd n>=1 : claims per residue
    c = K.Chain(K.automaton((0, 0), lambda s, j: [("e", 0)], lambda s: 1))
    step = lambda s, j: {0: [1, 2], 1: [1], 2: [2]}[s] if False else None
    even = K.Chain(K.automaton("p0", lambda s, j: {"p0": ["p1", "q"], "p1": ["p0"], "q": ["q"]}[s], lambda s: 1))
    a = [even.a(n) for n in range(12)]
    for r in (0, 1):
        v0 = [[n, str(a[n])] for n in (r, r + 2)]
        cl = dict(values=v0, rec=["0", "2", "0", "-1"], mod=[2, r], **{"from": r + 4})
        assert K.decide(even, cl)[0] == "proved", (a, r)
        bad = dict(cl, rec=["0", "3", "0", "-2"], values=v0)
        assert K.decide(even, bad)[0] == "refuted"


def test_random_mutations(seed=0, trials=150):
    """Random automata: the Berlekamp-Massey recurrence is proved, every mutated one refuted, and
    each verdict agrees with direct comparison of 400 terms."""
    rng = random.Random(seed)
    for _ in range(trials):
        n = rng.randint(2, 7)
        T = [[rng.randrange(n) for _ in range(rng.randint(0, 3))] for _ in range(n)]
        acc = [rng.randint(0, 2) for _ in range(n)]
        c = K.Chain(K.automaton(0, lambda s, j: T[s], lambda s: acc[s]))
        # characteristic polynomial of T annihilates from n>=N: use Faddeev-LeVerrier on ints
        M = [[T[i].count(j) for j in range(n)] for i in range(n)]
        cs, A = [], [[int(i == j) for j in range(n)] for i in range(n)]
        for k in range(1, n + 1):
            A = [[sum(M[i][l] * A[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
            t = sum(A[i][i] for i in range(n)); assert t % k == 0
            cs.append(t // k)
            A = [[A[i][j] - (t // k) * (i == j) for j in range(n)] for i in range(n)]
        good = dict(values=[], rec=[str(x) for x in cs], **{"from": n})
        assert K.decide(c, good)[0] == "proved"
        m = list(cs); m[rng.randrange(n)] += rng.choice((-1, 1))
        seq = [c.a(i) for i in range(400)]
        first = next((i for i in range(n, 400) if seq[i] != sum(x * seq[i - 1 - k] for k, x in enumerate(m))), None)
        v = K.decide(c, dict(good, rec=[str(x) for x in m]))
        assert (v[0], v[1]) == (("proved", None) if first is None else ("refuted", first)), (v, first)


def test_eventually():
    # a(n) = 2^n + (7 at n=3, 5 at n=6): the states of a path that dies, plus a full shift
    def step(s, j):
        if s == "x":
            return ["x", "x"]
        return [s + 1] if s < 8 else []
    m = K.automaton("s", lambda s, j: ["x", "x", 1] if s == "s" else step(s, j), lambda s: 1 if s in ("x", "s") else {3: 7, 6: 5}.get(s, 0))
    c = K.Chain(m)
    assert [c.a(n) for n in range(8)] == [1, 2, 4, 15, 16, 32, 69, 128]
    rec = dict(values=[], rec=["2"], **{"from": 1})
    assert K.decide(c, rec)[:2] == ("refuted", 3) and K.eventually(c, rec) == 8
    closed = dict(values=[[0, "1"]], rec=["2"], **{"from": 1})
    assert K.decide(c, closed)[0] == "refuted" and K.eventually(c, closed) == 7
    assert K.eventually(c, dict(closed, values=[[0, "3"]])) is None
    assert K.eventually(c, dict(rec, rec=["3"])) is None
    off = K.Chain(K.automaton(0, lambda s, j: [s + 1, s + 1] if s < 40 else [0], lambda s: int(s == 40)))  # first nonzero late
    assert K.eventually(off, dict(rec, rec=["0"])) is None


def test_eventually_gf():
    """A generating function whose numerator is longer than the chain is large."""
    two = K.Chain(K.automaton(0, lambda s, j: [0, 0], lambda s: 1))
    off_by = lambda k: dict(values=[[n, str(2 ** n + (n == k))] for n in range(k + 1)], rec=["2"], **{"from": k + 2})
    for k in (5, 9, 50):
        c = off_by(k); c["values"].append([k + 1, str(2 ** (k + 1))])
        assert K.decide(two, c)[:2] == ("refuted", k)
        assert K.eventually(two, c) == k + 1
    poly = dict(values=[[n, str(2 * (n == 5))] for n in range(6)], rec=["0"], **{"from": 6})
    assert K.eventually(K.Chain(K.automaton(0, lambda s, j: [], lambda s: 0)), poly) == 6


def test_vet():
    import verify as V
    ok = "import re\nfrom itertools import product\ndef model(name, nums):\n    return automaton(0, lambda s, j: [0, 0], lambda s: 1)"
    V.load(ok)
    for bad in ("import kernel", "import sys", "grid.__globals__", "g = (x for x in []); g.gi_frame", "import math\nmath.gcd = 1", "getattr(grid, 'x')",
                "__builtins__", "class A: pass"):
        try:
            V.load(bad + "\n" + ok)
        except K.ModelError:
            continue
        raise AssertionError(bad)


def test_claim_left_sides():
    import claims as C
    e = lambda l: C.extract(dict(off="0", data=["0", "1", "3", "6", "10"], F=["Empirical: " + l], C=[], auth="R. H. Hardin"))[0]
    for l in ("a(n) = (1/2)*n^2 + (1/2)*n", "2*a(n) = n^2 + n", "-2*a(n) = -n^2 - n"):
        assert [int(v) for _, v in e(l)[0]["values"]][:3] == [0, 1, 3], l
    assert e("a(n-1)+a(n) = n^2") == [] and e("x/(1-x) for n>5") == []


def test_true_recurrence():
    def step(s, j):
        return ["x", "x", 1] if s == "s" else ["x", "x"] if s == "x" else [s + 1] if s < 8 else []
    c = K.Chain(K.automaton("s", step, lambda s: 1 if s in ("x", "s") else {3: 7, 6: 5}.get(s, 0)))
    assert K.true_recurrence(c, 0) == ([2], 8)
    fib = K.Chain(K.automaton(0, lambda s, j: [0, 1] if s == 0 else [0], lambda s: 1))
    assert K.true_recurrence(fib, 0) == ([1, 1], 2)
    # a disturbance after the first window: the same candidate has to be tried again on a longer one
    late = K.Chain(K.automaton("s", lambda s, j: ["x", "x", 1] if s == "s" else ["x", "x"] if s == "x" else [s + 1] if s < 60 else [], lambda s: 1 if s in ("x", "s") else int(s == 55)))
    assert K.true_recurrence(late, 0) == ([2], 57)


def test_order():
    fib = K.Chain(K.automaton(0, lambda s, j: [0, 1] if s == 0 else [0], lambda s: 1))
    assert K.decide_order(fib, {"order": 2}, 0)[:3] == ("proved", [1, 1], 2)
    assert K.decide_order(fib, {"order": 3}, 0)[:3] == ("proved", [1, 1], 2)
    assert K.decide_order(fib, {"order": 1}, 0)[0] == "refuted"
    def step(s, j):
        return ["x", "x", 1] if s == "s" else ["x", "x"] if s == "x" else [s + 1] if s < 8 else []
    c = K.Chain(K.automaton("s", step, lambda s: 1 if s in ("x", "s") else {3: 7, 6: 5}.get(s, 0)))
    assert K.decide_order(c, {"order": 1}, 0)[:3] == ("proved", [2], 8)
    # large coefficients: a walk on 30 states with weights, order 30, compared with the exact terms
    import random
    rng = random.Random(5)
    w = {s: [rng.randrange(30) for _ in range(300)] for s in range(30)}
    big = K.Chain(K.automaton(0, lambda s, j: w[s], lambda s: s + 1))
    rec, n0 = K.true_recurrence(big, 0)
    assert max(abs(x) for x in rec) > 1 << 100
    assert all(big.a(n) == sum(x * big.a(n - i - 1) for i, x in enumerate(rec)) for n in range(n0, n0 + 80))


def test_lattice():
    """barvinok counts against brute force, and decisions on true and corrupted recurrences"""
    cases = [
        ("a,b,c", "-n<=a<=n and -n<=b<=n and -n<=c<=n and a+b+c=0 and 2a+b != 0",
         lambda n: sum(abs(a + b) <= n and 2 * a + b != 0 for a in range(-n, n + 1) for b in range(-n, n + 1))),
        ("a,b,c", "0<=a<=n and 0<=b<=n and 0<=c<=n and 3a+2b=c+n",
         lambda n: sum(3 * a + 2 * b == c + n for a in range(n + 1) for b in range(n + 1) for c in range(n + 1))),
        ("a,b,c", "0<=a<=n and 0<=b<=n and 0<=c<=n and not (a+b=n) and (exists k: a+c=3k) and (a<b or b<c-2)",
         lambda n: sum(a + b != n and (a + c) % 3 == 0 and (a < b or b < c - 2) for a in range(n + 1) for b in range(n + 1) for c in range(n + 1))),
    ]
    for v, c, f in cases:
        L = Lt.LatticeCount(Lt.lattice(v, c))
        for n in range(0, 16):
            assert L.a(n) == f(n), (c, n, L.a(n), f(n), L.text)
        poly = (1,)                         # the count is annihilated by (1-x^L)^(D+1) from T on
        for _ in range(L.D + 1):
            poly = C.pmul(poly, (1,) + (0,) * (L.L - 1) + (-1,))
        rec = [str(-int(x)) for x in poly[1:]]
        good = dict(values=[], rec=rec, **{"from": L.N + L.T})
        assert K.decide(L, good)[0] == "proved"
        bad = list(rec); bad[0] = str(int(bad[0]) + 1); bad[1] = str(int(bad[1]) - 1)
        assert K.decide(L, dict(good, rec=bad))[0] == "refuted"


if __name__ == "__main__":
    for k, f in list(globals().items()):
        if k.startswith("test_"):
            f(); print("ok", k)
