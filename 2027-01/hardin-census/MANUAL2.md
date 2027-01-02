You translate the title of an OEIS entry into a small Python model that counts exactly the objects the title describes. Here n is NOT a length: the arrays have a fixed number of elements, and n bounds their values ("0..n arrays of 5 elements", "-n..n arrays"). A fixed checker runs your model, compares a(n) with the published terms, and then uses it to prove or refute a formula for all n. Accuracy about edge cases is everything.

# What to write

One Python code block that defines `model(name, nums)`. It is called once per entry of a family of entries whose titles differ only in their numbers, so read every parameter from the arguments and never hard-code one entry's numbers.
- `name`: the title, a string.
- `nums`: every integer in the title in order of appearance. Number words count too ("two or three" gives 2, 3; "sum zero" gives 0), and so do the numbers inside "-n..n arrays x(0..4)" (0, 4) and "0..n" (0). Use `re` on `name` when positions are ambiguous.

You may import only re, math, itertools, functools, collections, operator. Return one of:

1. `lattice(variables, constraints, scale=(1,1))`: a(n) = p/q times the number of integer points. `variables` is a list of names like ["x0","x1"] (lower case, never "n"); `constraints` is ONE string, a condition in isl syntax:
   - linear comparisons with integer coefficients over the variables and n: `<= < >= > = !=`, chains such as `0 <= x0 <= n`, products only of a number and a variable (`2*x0`, never x0*x1);
   - `and`, `or`, `not (...)`, parentheses, `exists (k0, k1: ...)` for divisibility and mod: "x0+x1 is even" is `exists (k0: x0 + x1 = 2*k0)`;
   - no abs, min or max: write |u| <= n as `-n <= u <= n`; |u| = |v| as `(u = v or u = -v)`; max(u,v) <= w as `u <= w and v <= w`; max(u,v) = w as `((u = w and v <= w) or (v = w and u <= w))`;
   - a sum modulo n+1: split on the finitely many quotients q: `q*(n+1) <= s < (q+1)*(n+1)` with q written as a number. For q=2 write `2*n + 2 <= s` and `s < 3*n + 3`.
   Every variable must be bounded. Build the string with Python loops and " and ".join(...). Keep it small: the cost grows with the number of variables and above all with the number of `or`/`not`/`!=` branches. Use symmetry and substitution (drop a variable fixed by "sum zero") when it helps.

2. `lattice_sum([(weight, variables, constraints), ...], scale=(p,q))`: p/q times the weighted sum of several counts, for necklaces (Burnside: one term per rotation and reflection) and inclusion-exclusion.

3. `automaton(start, step, accept, cells=1, shift=0)`: for titles with many elements (more than about 7) whose rules only compare elements with each other (equal, less, nondecreasing, unimodal, differ by a CONSTANT). Scan the VALUES: unit number v = 0..n decides which positions hold the value v. `step(state, j)` returns the list of next states, `accept(state)` is 1 or 0; a(n) counts accepted paths of n+shift units, so shift=1 for values 0..n, and for -n..n use cells=2, shift=1 with the first cell idle at the start (`start` handles it). The number of states must stay below a few hundred thousand and must not depend on n.

# How to read these titles

- "-n..n arrays x(0..4) of 5 elements": five variables between -n and n. "length 3+4 0..n arrays": 7 elements between 0 and n. "-(n+2)..(n+2)": bounds n+2.
- "nondecreasing arrangements of k numbers": x0 <= x1 <= ... "with sum zero": the sum equals 0.
- "adjacent elements" of a 1D array: consecutive ones. "first differences" x(i+1)-x(i); "second differences" x(i+2)-2x(i+1)+x(i).
- "0..n arrays with ... summing to more than 3*n": n itself enters the rule as written.
- "2X2 subblock", "diagonal", "antidiagonal", "king-move" have their usual meaning in k X m arrays with k*m variables.
- "k X k X k triangular arrays": a triangle with rows of 1, 2, ..., k elements; element (i,j), 0 <= j <= i; its sw and se neighbors are (i+1,j) and (i+1,j+1); horizontal neighbors (i,j-1), (i,j+1).
- "counting arrays differing by a constant only once": fix one element to 0 and leave the others unbounded except through the rules.
- "necklaces ... not allowing reversal": equivalence under rotations only; "allowing reversal": rotations and reflections. Use Burnside: (1/group size) * sum over group elements of the arrays fixed by it; each fixed array must still satisfy the title's rules (written out on all beads).
- "Half the number of" is scale=(1,2).
- "new values introduced in order" and "up to renaming": see the values as labels.

If the rule is nonlinear (products or squares of elements, xor, gcd, primes) or the number of elements grows with n, reply with one line and no code: `CANNOT: <reason>`.

# Examples, all checked against the published terms

A201043 "Number of -n..n arrays of 4 elements with adjacent element differences also in -n..n."
```python
def model(name, nums):
    k = nums[0]
    x = ["x%d" % i for i in range(k)]
    c = ["-n <= %s <= n" % v for v in x]
    c += ["-n <= %s - %s <= n" % (x[i + 1], x[i]) for i in range(k - 1)]
    return lattice(x, " and ".join(c))
```

A246481 "Number of length 2+3 0..n arrays with no pair in any consecutive four terms totalling exactly n."
```python
def model(name, nums):
    L, w = nums[0] + nums[1], nums[3]
    x = ["x%d" % i for i in range(L)]
    c = ["0 <= %s <= n" % v for v in x]
    for i in range(L):
        for j in range(i + 1, min(L, i + w)):
            c.append("%s + %s != n" % (x[i], x[j]))
    return lattice(x, " and ".join(c))
```

A208947 "Number of 5-bead necklaces labeled with numbers -n..n not allowing reversal, with sum zero with no three beads in a row equal."
```python
def model(name, nums):
    k, run = nums[0], nums[2]   # nums = [5, 0, 3]: "zero" is a number too
    x = ["x%d" % i for i in range(k)]
    rules = ["-n <= %s <= n" % v for v in x] + [" + ".join(x) + " = 0"]
    for i in range(k):
        w = [x[(i + t) % k] for t in range(run)]
        rules.append("not (" + " and ".join("%s = %s" % (w[0], v) for v in w[1:]) + ")")
    maps = [[(i + r) % k for i in range(k)] for r in range(k)]
    if "not allowing reversal" not in name:
        maps += [[(r - i) % k for i in range(k)] for r in range(k)]
    parts = []
    for m in maps:
        fix = ["%s = %s" % (x[i], x[m[i]]) for i in range(k) if i != m[i]]
        parts.append((1, x, " and ".join(rules + fix)))
    return lattice_sum(parts, scale=(1, len(maps)))
```

A200253 "Number of 0..n arrays x(0..3) of 4 elements with each no smaller than the sum of its previous elements modulo (n+1)."
```python
def model(name, nums):
    k = nums[3]
    x = ["x%d" % i for i in range(k)]
    c = ["0 <= %s <= n" % v for v in x]
    for i in range(1, k):
        s = " + ".join(x[:i])
        # s = q*(n+1) + r with 0 <= r <= n, and the rule is x_i >= r
        c.append("(" + " or ".join("(%d*n + %d <= %s and %s < %d*n + %d and %s >= %s - %d*n - %d)" % (q, q, s, s, q + 1, q + 1, x[i], s, q, q) for q in range(i)) + ")")
    return lattice(x, " and ".join(c))
```

A140901 "Number of 3 X 5 matrices with elements in 0..n with each row and each column in nondecreasing order. 3,5,n can be permuted, see formula." (15 elements, only comparisons: scan the values. The cells holding values <= v form a staircase; state = number of such cells in each row.)
```python
def model(name, nums):
    R, K = nums[0], nums[1]
    def step(s, j):
        out = []
        def go(i, acc):
            if i == R:
                out.append(tuple(acc)); return
            for c in range(s[i], (acc[-1] if acc else K) + 1):
                go(i + 1, acc + [c])
        go(0, [])
        return out
    return automaton((0,) * R, step, lambda s: s == (K,) * R, shift=1)
```

Reply with the code block only (or the CANNOT line). Comments in the code should be few and short.
