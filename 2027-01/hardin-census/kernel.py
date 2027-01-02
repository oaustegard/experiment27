"""The trusted kernel: decide a linear-recurrence claim about a counting automaton, exactly.

A *model* (written by a worker, never trusted) is a finite automaton whose accepted
paths are the objects an OEIS entry counts. The kernel
  1. explores the reachable states,
  2. merges states by an equivalence that it re-checks exactly (ordinary lumpability),
  3. compares a(n) with every published term,
  4. decides each claim for ALL n, in integers, with no floating point and no guessing.

Step 4. Let T be the (merged) transfer matrix for one increment of n, u the acceptance
vector and s the start state, so a(n) = (T^(n+shift) u)[s]. For a claimed recurrence
a(n) = sum c_i a(n-i) put r_m = T^(m+d) u - sum c_i T^(m+d-i) u, a vector of integers.
The claim fails at n exactly when r_(n-d+shift)[s] != 0. Since r_(m+1) = T r_m:
  * if some r_m is the zero vector, every later one is too;
  * otherwise, by Cayley-Hamilton, N consecutive zeros of r_m[s] (N = dim T) force all
    later ones to be zero.
Either way a finite computation settles infinitely many n. A nonzero r_m[s] is an explicit
counterexample.

Runs on CPython and PyPy, standard library only.
"""
import time


class ModelError(Exception):
    pass


class Budget(Exception):
    pass


def automaton(start, step, accept, cells=1, shift=0, distinct=False, scale=(1, 1)):
    """Raw model. step(state, j) yields the next states, one per choice made at cell j of
    a unit (repeat a state to count it twice). `cells` steps make one unit; a(n) counts
    accepted paths of n+shift units. distinct=True: step yields (label, state) pairs and
    a(n) counts distinct label sequences that have at least one accepted path.
    scale=(p, q): a(n) is p/q times the count."""
    return dict(start=start, step=step, accept=accept, cells=int(cells), shift=int(shift), distinct=bool(distinct),
                scale=(int(scale[0]), int(scale[1])))


_DEAD = object()                       # a cell no later rule may read


class _G:
    """Window accessor handed to grid hooks: g(di, dj) is the cell di rows below and dj
    columns right of the current cell, or None when that cell is off the array. Reading
    outside the declared window raises, so a wrong window is an error, not a wrong count."""
    __slots__ = ("cells", "pos", "W", "lim")

    def __call__(self, di, dj):
        u, d, l, r = self.lim
        if di < -u or di > d or dj < -l or dj > r:
            raise ModelError("g(%d,%d) is outside the declared window up=%d down=%d left=%d right=%d" % (di, dj, u, d, l, r))
        j = self.pos % self.W + dj
        if j < 0 or j >= self.W:
            return None
        p = self.pos + di * self.W + dj
        if p >= len(self.cells):
            if di == 0 and dj > 0 and d == 0:
                raise ModelError("g(%d,%d) is not placed yet" % (di, dj))
            return None
        v = self.cells[p]
        if v is _DEAD:
            raise ModelError("g(%d,%d) reads a cell already dropped" % (di, dj))
        return v


def grid(W, values, check=None, up=1, down=1, left=1, right=1, place=None, aux0=0, final=None, shift=0, row_end=None, scale=(1, 1)):
    """Arrays with W fixed columns and n+shift rows, built cell by cell.

    values  iterable of cell values, or a function j -> iterable
    check   check(aux, g, j): called once for every cell, when all cells within `up` rows
            above, `down` rows below, `left` columns left and `right` columns right are known.
            Return the new aux, or None to reject the array.
    place   place(aux, g, j, v): called when a cell is placed, before its later neighbours
            exist. g(0,0) is the new cell; cells right of it in its row are not placed yet.
            Return the new aux, or None to reject.
    row_end row_end(aux, g): called after the last cell of each row is placed, with g at that
            cell: g(0,-k) reaches the whole row and g(-i,-k) the `up` rows above it.
    final   final(aux) -> bool/int, called at the end (default: accept).
    """
    W = int(W)
    vals = values if callable(values) else None
    fixed = None if vals else tuple(values)
    H = up + down                       # rows of history kept
    NOWHERE = None

    if min(up, down, left, right) < 0 or W < 1:
        raise ModelError("W must be >= 1 and up, down, left, right >= 0")
    CHECK = (up, down, left, right)
    PLACE = (up, 0, left, right)
    ROWEND = (up, 0, W, 0)

    def mk(cells, pos, lim):
        g = _G()
        g.cells = cells
        g.pos = pos
        g.W = W
        g.lim = lim
        return g

    # after column j is placed, cells of the oldest row left of this column are never read again
    dead = [0] * W
    if H and row_end is None:
        for j in range(W - 1):
            dead[j] = max(0, min(W, j + 1 - right - left))

    # state: (aux, cells) with cells = last H*W placed cells before the current row (None
    # padding above the array) + the placed part of the current row
    start = (aux0, (NOWHERE,) * (H * W))

    def run_checks(aux, cells, j):
        # the new cell sits in row H (0-based) of `cells`, column j; newly complete are the
        # cells of row H-down whose right neighbours are all placed
        if check is None:
            return aux
        r = H - down
        lo = j - right
        hi = j - right if j < W - 1 else W - 1
        for c in range(max(lo, 0), hi + 1):
            p = r * W + c
            if cells[p] is None:
                return aux              # that row lies above the array
            aux = check(aux, mk(cells, p, CHECK), c)
            if aux is None:
                return None
        return aux

    def step(state, j):
        aux, cells = state
        out = []
        for v in (vals(j) if vals else fixed):
            c2 = cells + (v,)
            a2 = aux
            if place is not None:
                a2 = place(a2, mk(c2, H * W + j, PLACE), j, v)
                if a2 is None:
                    continue
            a2 = run_checks(a2, c2, j)
            if a2 is None:
                continue
            if j == W - 1:
                if row_end is not None:
                    a2 = row_end(a2, mk(c2, H * W + j, ROWEND))
                    if a2 is None:
                        continue
                c2 = c2[W:]
            elif dead[j] and c2[0] is not None:
                c2 = (_DEAD,) * dead[j] + c2[dead[j]:]
            out.append((a2, c2))
        return out

    def accept(state):
        aux, cells = state
        if check is not None and down:
            # rows below the last one do not exist
            for i in range(H - down, H):
                if cells[i * W] is None:
                    continue
                for c in range(W):
                    aux = check(aux, mk(cells, i * W + c, CHECK), c)
                    if aux is None:
                        return 0
        return int(final(aux)) if final is not None else 1

    return automaton(start, step, accept, cells=W, shift=shift, scale=scale)


# ---------------------------------------------------------------- exploration

def _determinize(model):
    step, accept, cells = model["step"], model["accept"], model["cells"]

    def dstep(S, j):
        by = {}
        for q in S:
            for lab, t in step(q, j):
                by.setdefault(lab, set()).add(t)
        return [frozenset(v) for v in by.values()]

    def dacc(S):
        return 1 if any(accept(q) for q in S) else 0

    return automaton(frozenset([model["start"]]), dstep, dacc, cells=cells, shift=model["shift"])


def explore(model, max_states, deadline):
    if model.get("distinct"):
        model = _determinize(model)
    step, cells = model["step"], model["cells"]
    if not 1 <= cells <= 64:
        raise ModelError("cells must be between 1 and 64")
    index = [dict() for _ in range(cells)]
    nodes = []                     # (phase, state)
    succ = []
    index[0][model["start"]] = 0
    nodes.append((0, model["start"]))
    i = 0
    while i < len(nodes):
        ph, st = nodes[i]
        nxt = (ph + 1) % cells
        idx = index[nxt]
        row = []
        for t in step(st, ph):
            k = idx.get(t)
            if k is None:
                k = idx[t] = len(nodes)
                nodes.append((nxt, t))
            row.append(k)
        succ.append(row)
        i += 1
        if not i & 1023:
            if len(nodes) > max_states:
                raise Budget("more than %d states" % max_states)
            if time.time() > deadline:
                raise Budget("time limit while exploring states (%d so far)" % len(nodes))
    phase = [p for p, _ in nodes]
    acc = []
    for p, st in nodes:
        if p == 0:
            v = int(model["accept"](st))
            if v < 0:
                raise ModelError("accept returned a negative number")
            acc.append(v)
        else:
            acc.append(0)
    return phase, acc, succ


def _mix(x):
    x = (x * 0x9E3779B97F4A7C15 + 0x632BE59BD9B4E019) & 0xFFFFFFFFFFFFFFFF
    x ^= x >> 29
    return (x * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF


def lump(phase, acc, succ, deadline):
    """Coarsest partition found by hashing, then verified exactly. Returns the quotient."""
    n = len(succ)
    ids = {}
    cls = [ids.setdefault((phase[i], acc[i]), len(ids)) for i in range(n)]
    count = len(ids)
    while True:
        h = [_mix(c + 1) >> 8 for c in range(count)]
        ids = {}
        new = [0] * n
        for i in range(n):
            s = 0
            for k in succ[i]:
                s += h[cls[k]]
            key = (cls[i], s)
            v = ids.get(key)
            if v is None:
                v = ids[key] = len(ids)
            new[i] = v
        cls = new
        if len(ids) == count:
            break
        count = len(ids)
        if time.time() > deadline:
            raise Budget("time limit while merging states")
    # exact check: same phase, same acceptance, same multiset of successor classes
    rows = [None] * count
    meta = [None] * count
    for i in range(n):
        row = {}
        for k in succ[i]:
            c = cls[k]
            row[c] = row.get(c, 0) + 1
        c = cls[i]
        if rows[c] is None:
            rows[c] = row
            meta[c] = (phase[i], acc[i])
        elif rows[c] != row or meta[c] != (phase[i], acc[i]):
            raise AssertionError("hash collision while merging states")
    return rows, meta, cls[0]


class Chain:
    """a(n) = (T^(n+shift) u)[s] in exact integers, on the merged automaton."""

    def __init__(self, model, max_states=400000, seconds=60.0):
        self.deadline = time.time() + seconds
        self.shift = model["shift"]
        self.num, self.den = model.get("scale", (1, 1))
        if self.num < 1 or self.den < 1:
            raise ModelError("scale must be a pair of positive integers")
        cells = model["cells"]
        phase, acc, succ = explore(model, max_states, self.deadline)
        self.raw_states = len(succ)
        rows, meta, s = lump(phase, acc, succ, self.deadline)
        layers = [[i for i in range(len(rows)) if meta[i][0] == p] for p in range(cells)]
        pos = {}
        for L in layers:
            for a, i in enumerate(L):
                pos[i] = a
        self.layers = [[[(pos[k], w) for k, w in sorted(rows[i].items())] for i in L] for L in layers]
        self.s = pos[s]
        self.N = len(layers[0])
        self.U = [[meta[i][1] for i in layers[0]]]

    def matvec(self, v):
        for L in reversed(self.layers):
            v = [sum([w * v[k] for k, w in row]) for row in L]
        return v

    def vec(self, m):
        while len(self.U) <= m:
            if time.time() > self.deadline:
                raise Budget("time limit in exact arithmetic")
            self.U.append(self.matvec(self.U[-1]))
        return self.U[m]

    def a(self, n):
        m = n + self.shift
        if m < 0:
            return None
        v = self.vec(m)[self.s] * self.num
        if v % self.den:
            raise ModelError("the count for n=%d is not divisible by %d" % (n, self.den))
        return v // self.den

    def stream(self, n0, n1):
        """(n, a(n)) for n0 <= n <= n1 without keeping the vectors."""
        v = self.vec(max(n0 + self.shift, 0))
        for n in range(max(n0, -self.shift), n1 + 1):
            if time.time() > self.deadline:
                raise Budget("time limit in exact arithmetic")
            x = v[self.s] * self.num
            if x % self.den:
                raise ModelError("the count for n=%d is not divisible by %d" % (n, self.den))
            yield n, x // self.den
            v = self.matvec(v)

    def decide_recurrence(self, coefs, n_from, modulus=1, residue=0):
        """Claim: a(n) = sum coefs[i-1] a(n-i) for every n >= n_from with n = residue mod modulus.
        Returns ("proved", how) or ("refuted", n)."""
        d = len(coefs)
        m = n_from - d + self.shift
        if m < 0:
            raise ModelError("the claim refers to a(%d), before the model starts" % (n_from - d))
        nz = [(i + 1, c) for i, c in enumerate(coefs) if c]
        top = self.vec(m + d)
        r = list(top)
        for i, c in nz:
            w = self.vec(m + d - i)
            r = [x - c * y for x, y in zip(r, w)]
        need = self.N * modulus + modulus
        t = 0
        while True:
            n = n_from + t
            if not any(r):
                return "proved", "vector identity from n=%d" % n
            if (n - residue) % modulus == 0 and r[self.s]:
                return "refuted", n
            t += 1
            if t > need:
                return "proved", "%d consecutive zeros, dimension %d" % (need, self.N)
            if time.time() > self.deadline:
                raise Budget("time limit while deciding")
            r = self.matvec(r)


def decide(chain, claim):
    """claim: {"values": [[n, v], ...], "rec": [c1..cd] or None, "from": n, "mod": [m, r]}"""
    for n, v in claim.get("values", []):
        got = chain.a(n)
        if got is None:
            raise ModelError("the claim refers to a(%d), before the model starts" % n)
        if got != int(v):
            return "refuted", n, "value"
    if claim.get("rec") is None:
        return "proved", None, "finite"
    m, r = claim.get("mod") or (1, 0)
    verdict, info = chain.decide_recurrence([int(c) for c in claim["rec"]], claim["from"], m, r)
    if verdict == "refuted":
        return "refuted", info, "recurrence"
    return "proved", None, info


def eventually(chain, claim):
    """For a refuted claim: the smallest n0 from which it holds for every later n, or None if it
    fails for infinitely many n.

    The error e(n) (claimed minus true value, or the residual of the recurrence) satisfies a linear
    recurrence. On an automaton, after N steps (N = dimension) the nilpotent part is gone, and from
    there the error is zero for ever once it is zero at N + d consecutive n of the residue class;
    a nonzero error after that point therefore comes back for ever. On a lattice count the same
    holds after the threshold T with N = period * (degree + 1)."""
    rec = claim.get("rec")
    if rec is None:
        return None
    c = [int(x) for x in rec]
    d = len(c)
    nz = [(i + 1, x) for i, x in enumerate(c) if x]
    m, r = claim.get("mod") or (1, 0)
    vals = {int(n): int(v) for n, v in claim.get("values", [])}
    start = min(vals) if vals else claim["from"]
    burn = max(start, chain.T + d) if hasattr(chain, "T") else start + (chain.N + 1) * m
    if vals:                                  # a generating function's numerator can outlast the chain's transient
        burn = max(burn, claim["from"])
    stop = burn + (chain.N + d + 1) * m
    lo = min(start, claim["from"] - d)
    hist, last = {}, None
    for n, a in chain.stream(lo, stop):
        if vals:
            if n in vals:
                hist[n] = vals[n]
            elif n >= claim["from"] and all(n - i in hist for i, _ in nz):
                hist[n] = sum(x * hist[n - i] for i, x in nz)
            if n not in hist or (n - r) % m:
                continue
            bad = hist[n] != a
        else:
            hist[n] = a
            if n < claim["from"] or (n - r) % m:
                continue
            bad = a != sum(x * hist[n - i] for i, x in nz)
        if bad:
            last = n
            if n >= burn:
                return None
        hist.pop(n - d - 1, None)
    return start if last is None else last + 1


def first_valid(chain, claim, off):
    """Smallest n from which the claimed recurrence holds, using terms from the entry's offset on
    (after decide said proved)."""
    c = [int(x) for x in claim["rec"]]
    d = len(c)
    n = claim["from"]
    while n - 1 - d >= off:
        k = n - 1
        if chain.a(k) != sum(x * chain.a(k - i - 1) for i, x in enumerate(c) if x):
            break
        n = k
    return n


def _bm(s, p):
    """Berlekamp-Massey: the shortest c with s[i] = sum c[j-1] s[i-j] mod p."""
    C, B, l, m, b = [1], [1], 0, 1, 1
    for i in range(len(s)):
        d = s[i]
        for j in range(1, min(l, len(C) - 1) + 1):
            d += C[j] * s[i - j]
        d %= p
        if d == 0:
            m += 1
            continue
        T = list(C)
        q = d * pow(b, p - 2, p) % p
        C += [0] * (len(B) + m - len(C))
        for j, y in enumerate(B):
            C[j + m] = (C[j + m] - q * y) % p
        if 2 * l <= i:
            l, B, b, m = i + 1 - l, T, d, 1
        else:
            m += 1
    C += [0] * (l + 1 - len(C))
    return [-x % p for x in C[1:l + 1]]


def decide_order(chain, claim, off):
    """Claim: "recurrence of order r". The entry does not say from which n it holds, so the claim is read as
    "a recurrence of order <= r holds from some n on". Returns (verdict, coefs or None, first n, how).
    Once a recurrence of order d with nonzero last coefficient is proved and the window it came from needs d
    mod p, no shorter recurrence holds over the rationals for any tail of the sequence."""
    t = true_recurrence(chain, off)
    if t is None:
        return "undecided", None, None, "no recurrence of order 600 or less found"
    d = len(t[0]) if any(t[0]) else 0
    if d > claim["order"]:
        return "refuted", t[0], t[1], "the shortest recurrence has order %d" % d
    return "proved", t[0], t[1], "recurrence of order %d proved from n=%d" % (d, t[1])


def true_recurrence(chain, off, max_order=600):
    """Shortest recurrence with integer coefficients that holds from some n on, proved by decide.
    Returns (coefs, first n where it holds) or None if none of order <= max_order is found.

    Berlekamp-Massey mod p proposes a candidate from a window that skips the first terms; windows
    grow until the order is well below half their length and the candidate is proved. Its last
    coefficient is nonzero, so no shorter recurrence can take over at a later n."""
    p = (1 << 1279) - 1                        # prime; coefficients can pass 2^200 at order 90
    top = min(2 * max_order + 60, 2 * (chain.N + getattr(chain, "T", 0)) + 60) * 4 // 3 + 4
    terms, L, tried = [], 48, None
    it = chain.stream(off, off + top)
    while True:
        L = min(L, top)
        while len(terms) < L:
            terms.append(next(it)[1])
        w = terms[L // 4:]
        c = _bm([x % p for x in w], p)
        while c and c[-1] == 0:
            c.pop()
        if 2 * len(c) + 16 <= len(w) and c != tried:
            tried = c
            q = [x if x <= p // 2 else x - p for x in c] or [0]
            d = len(q)
            if all(abs(x) <= 1 << 1000 for x in q):
                nz = [(i + 1, x) for i, x in enumerate(q) if x]
                k = L - 1
                while k >= d and terms[k] == sum(x * terms[k - i] for i, x in nz):
                    k -= 1
                n0 = off + k + 1               # first n of the unbroken run that reaches the window's end
                if k < L // 4 + d and decide(chain, {"values": [], "rec": [str(x) for x in q], "from": n0})[0] == "proved":
                    return q, n0
        if L == top:
            return None
        L *= 2


def minimal_recurrence(chain, p=2147483629):
    """Order of the minimal recurrence of a(n) mod p (Berlekamp-Massey on 2N+2 terms)."""
    L = min(2 * chain.N + 4, 1200)
    s = [chain.vec(m)[chain.s] % p for m in range(L)]
    C, B, l, m, b = [1], [1], 0, 1, 1
    for i in range(L):
        d = s[i]
        for j in range(1, l + 1):
            if j < len(C):
                d += C[j] * s[i - j]
        d %= p
        if d == 0:
            m += 1
            continue
        T = list(C)
        q = d * pow(b, p - 2, p) % p
        C += [0] * (len(B) + m - len(C))
        for j, y in enumerate(B):
            C[j + m] = (C[j + m] - q * y) % p
        if 2 * l <= i:
            l, B, b, m = i + 1 - l, T, d, 1
        else:
            m += 1
    return l
