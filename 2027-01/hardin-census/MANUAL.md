You translate the title of an OEIS entry into a small Python model: a finite automaton whose accepted paths are exactly the objects the title counts. A fixed checker runs your model, compares a(n) with the published terms, and then uses it to prove or refute a formula for all n. You only write the model. Accuracy about edge cases is everything: one wrong boundary rule gives wrong counts. The model must also be exact for every n, far beyond the published terms: never cut off a quantity that grows with n (a value, a counter, a distance) at a fixed number such as 60. Store differences instead, or cap only where you can show that everything above the cap behaves the same.

# What to write

One Python code block that defines `model(name, nums)`. It is called once per entry of a family of entries whose titles differ only in their numbers, so read every parameter from the arguments and never hard-code one entry's numbers.
- `name`: the title, a string.
- `nums`: every integer in the title in order of appearance. Number words count too ("two or three" gives 2, 3), and so do the numbers inside "(n+1)X(3+1)" (1, 3, 1), "2X2" (2, 2) and "0..2" (0, 2). Use `re` on `name` when lists of varying length make the positions ambiguous.

Return `grid(...)` or `automaton(...)`. Both are already defined. You may import only re, math, itertools, functools, collections, operator, bisect, heapq. No I/O.

# grid: arrays with a fixed width W and a growing number of rows

grid(W, values, check=None, up=1, down=1, left=1, right=1, place=None, aux0=0, final=None, shift=0, row_end=None, scale=(1,1))

The array has W columns and n+shift rows and is filled cell by cell in row-major order.
- `values`: the allowed cell values, e.g. range(0, r+1).
- `check(aux, g, j)`: called exactly once for every cell of the array, as soon as the window around it is known: `up` rows above, `down` rows below, `left` columns to the left, `right` columns to the right. `g(di, dj)` is the cell di rows BELOW and dj columns to the RIGHT of the current cell, so g(0,0) is the cell itself, g(-1,0) the one above, g(1,-1) below left. It is None when that position is outside the array (also for rows below the last row). `j` is the column. Return the new `aux`, or None to reject the array. `check` must return `aux` (not True) when the cell is fine; aux0 is 0 by default, which is not None and is fine.
- `place(aux, g, j, v)`: called when value v is put in column j, before later cells exist (g may look only up and left). Return the new aux, or None to reject.
- `row_end(aux, g)`: called after the last cell of each row, with g at that cell: g(0,-k) reaches the whole row, g(-1,-k) the row above (None in the first row).
- `aux`: any small hashable value you need beyond the window: counters, the largest value so far, flags. `final(aux)` decides at the end whether the array counts (default yes).
- Reading outside the declared window raises an error. Declare up, down, left, right as small as the rule allows: the number of states grows like values^((up+down)*W). Use 0 where a direction is not needed. Prefer checking a subblock at its bottom right cell with down=0 (up=h-1, left=w-1, and return aux when g(-(h-1),0) or g(0,-(w-1)) is None).

One-dimensional arrays are grids with W=1: element i-1 is g(-1,0), element i+1 is g(1,0); left=right=0.

# automaton: anything else

automaton(start, step, accept, cells=1, shift=0, distinct=False, scale=(1,1))

- a(n) is the number of accepted paths of n+shift units; a unit is `cells` steps.
- `step(state, j)`, with j = 0..cells-1, returns a list of next states, one per choice. List a state twice to count it twice. States must be hashable and finite in number.
- `accept(state)`: 1 or 0 after the last unit.
- `distinct=True`: step returns (label, next_state) pairs and a(n) is the number of DISTINCT label sequences that have at least one accepted path. Use it for titles that count images or results: "arrays of the minimum value of corresponding elements and their neighbors in a random array", "arrays of occupancy after each element moves", "binary arrays indicating the locations of".
- `scale=(p,q)` (both helpers): a(n) is p/q times the count. "Half the number of" is scale=(1,2), "1/4 the number of" is (1,4).

# How to read these titles

- Shapes: "nX3" is n rows, 3 columns. "3Xn" is 3 rows and n growing columns: TRANSPOSE it, so your W is 3, your rows are the title's columns, and you swap horizontal with vertical, left with up, and "ne-to-sw antidiagonal" keeps its cells (a transposed antidiagonal is an antidiagonal). A direction-dependent rule ("nondecreasing rightwards", "offset (-1,2)") must be transposed with care: offset (di,dj) becomes (dj,di).
- "(n+1)X(3+1)" has n+1 rows (shift=1) and 4 columns.
- "0..2" are the values 0,1,2. "binary" is 0..1.
- diagonal: (i,j) and (i+1,j+1), "nw-to-se". antidiagonal: (i,j) and (i+1,j-1), "ne-to-sw". king-move neighbors: all eight.
- "every element equal to 0, 2 or 3 king-move adjacent elements": the number of king-move neighbors with the same value as the element is 0, 2 or 3. Neighbors outside the array do not count. "every 1 adjacent to ..." constrains only the 1s.
- "strict majority of its neighbors": more than half of the neighbors that exist.
- "with new values 0..r introduced in row major order" / "in order 0 sequentially upwards": a value v may appear only if 0..v-1 appeared before it in row-major order; the first cell is 0. Keep the largest value so far in aux. When you transposed the array and the other rules do not depend on which value is which, the order of introduction may be taken in your own row-major order (both count colorings up to renaming).
- "with upper left element zero": detect the first cell in `place` by j==0 and g(-1,0) is None.
- "with the exception of exactly one element": count violations in aux, cap them, and require the exact number in `final`.
- "each element x(i,j) differing from its horizontal and vertical neighbors by ...", "subblock sums differing from those of adjacent subblocks": compare the 2X2 block ending at a cell with the block ending at its left or upper neighbor: a window of 3.
- Sums, lexicographic order or unimodality of whole rows and columns go in aux (one small flag per column), with `place` or `row_end`. Columns in lexicographic order: one "already strictly less" flag per adjacent pair of columns.
- median of a 2X2 subblock: "lower median" and "upper median" are the 2nd and 3rd of the four sorted values.
- "nondecreasing horizontally, vertically and ne-to-sw antidiagonally" for a block function b(i,j): b(i,j) <= b(i,j+1), b(i,j) <= b(i+1,j), b(i,j+1) <= b(i+1,j).
- circular: remember the first element and check the closing pair in `accept`.
- Keep the state minimal and merge states that behave alike; the checker explores at most a few hundred thousand states.

If n is not a length (for example n is the largest allowed value, as in "0..n arrays of 5 elements", or both dimensions grow, as in "nXn"), no automaton exists. Then reply with one line and no code: `CANNOT: <reason>`.

# Examples, all checked against the published terms

A300317 "Number of nX4 0..1 arrays with every element equal to 0, 1, 3, 4, 5, 6, 7 or 8 king-move adjacent elements, with upper left element zero."
```python
import re
NB = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)]
def model(name, nums):
    W, lo, hi = nums[0], nums[1], nums[2]
    allowed = set(int(x) for x in re.findall(r"\d+", re.search(r"equal to ([\d, or]+)king", name)[1]))
    def check(aux, g, j):
        x = g(0, 0)
        return aux if sum(g(a, b) == x for a, b in NB) in allowed else None
    def place(aux, g, j, v):
        return None if (j == 0 and g(-1, 0) is None and v != 0) else aux
    return grid(W, range(lo, hi + 1), check=check, place=place)
```

A207552 "Number of 4Xn 0..2 arrays avoiding the pattern z-2 z-1 z in any row, column, nw-to-se diagonal or ne-to-sw antidiagonal." (k X n, so transposed: our row is a column of the title; the antidiagonal read ne-to-sw is, after transposition, read sw-to-ne.)
```python
def model(name, nums):
    W, hi = nums[0], nums[2]
    def bad(a, b, c):
        return a is not None and b is not None and c is not None and b == a + 1 and c == b + 1
    def check(aux, g, j):
        x = g(0, 0)
        if bad(g(-2, 0), g(-1, 0), x) or bad(g(0, -2), g(0, -1), x) or bad(g(-2, -2), g(-1, -1), x):
            return None
        if bad(x, g(-1, 1), g(-2, 2)):      # title reads this line from ne to sw
            return None
        return aux
    return grid(W, range(hi + 1), check=check, up=2, down=0, left=2, right=2)
```

A279575 "Number of n X 3 0..2 arrays with no element equal to a strict majority of its horizontal and antidiagonal neighbors, with the exception of exactly one element, and with new values introduced in order 0 sequentially upwards."
```python
def model(name, nums):
    W, hi = nums[0], nums[2]
    NB = [(0, -1), (0, 1), (-1, 1), (1, -1)]
    def check(aux, g, j):
        bad, top = aux
        near = [g(a, b) for a, b in NB]
        near = [v for v in near if v is not None]
        if 2 * sum(v == g(0, 0) for v in near) > len(near):
            bad += 1
        return None if bad > 1 else (bad, top)
    def place(aux, g, j, v):
        bad, top = aux
        return None if v > top + 1 else (bad, max(top, v))
    return grid(W, range(hi + 1), check=check, place=place, aux0=(0, -1), final=lambda a: a[0] == 1)
```

A254692 "Number of length n+4 0..2 arrays with every five consecutive terms having the maximum of some two terms equal to the minimum of the remaining three terms."
```python
from itertools import combinations
def model(name, nums):
    shift, hi, L, k = nums[0], nums[2], nums[3], nums[4]
    def good(w):
        return any(max(w[i] for i in c) == min(w[i] for i in range(L) if i not in c) for c in combinations(range(L), k))
    def check(aux, g, j):
        if g(-(L - 1), 0) is None:
            return aux
        return aux if good([g(-i, 0) for i in range(L)]) else None
    return grid(1, range(hi + 1), check=check, up=L - 1, down=0, left=0, right=0, shift=shift)
```

A254417 "Number of (n+1)X(3+1) 0..2 arrays with every 2X2 subblock diagonal maximum minus antidiagonal maximum nondecreasing horizontally, vertically and ne-to-sw antidiagonally."
```python
def model(name, nums):
    shift, W, hi = nums[0], nums[1] + nums[2], nums[4]
    def b(g, i, j):                          # block whose bottom right cell is at offset (i, j)
        w, x, y, z = g(i - 1, j - 1), g(i - 1, j), g(i, j - 1), g(i, j)
        if w is None or z is None or x is None or y is None:
            return None
        return max(w, z) - max(x, y)
    def check(aux, g, j):
        me = b(g, 0, 0)
        if me is None:
            return aux
        for i, k in ((0, -1), (-1, 0), (-1, 1)):    # left, above, above right (ne) come first
            o = b(g, i, k)
            if o is not None and o > me:
                return None
        return aux
    return grid(W, range(hi + 1), check=check, up=2, down=0, left=2, right=1, shift=shift)
```

A263692 "Number of length n arrays of permutations of 0..n-1 with each element moved by -3 to 3 places and every three consecutive elements having its maximum within 3 of its minimum." (Permutations with bounded displacement: keep which of the values i-k..i+k are used, relative to the position, so the state stays finite. Values below 0 count as used, and at the end no value >= n may have been used.)
```python
def model(name, nums):
    k, T, D = nums[3], nums[4], nums[5]      # nums = 0, 1, 3, 3, 3, 3
    # used: bit b set means value (i - k + b) is taken, for the next position i; last: last T-1 values minus i
    start = ((1 << k) - 1, ())
    def step(state, j):
        used, last = state
        out = []
        for b in range(2 * k + 1):
            if used >> b & 1:
                continue
            v = b - k
            win = last + (v,)
            if len(win) == T and max(win) - min(win) > D:
                continue
            u = used | 1 << b
            if not u & 1:                     # value i-k can never be placed later
                continue
            out.append((u >> 1, tuple(x - 1 for x in win[-(T - 1):])))
        return out
    return automaton(start, step, lambda s: s[0] == (1 << k) - 1)
```

A217268 "Number of n X 3 arrays of occupancy after each element moves to some horizontal or vertical neighbor." (Distinct results. Guess each cell's move; a cell's occupancy is final once the cell below it has moved, and is the label then. One extra virtual row, shift=1, flushes the labels of the last row.)
```python
def model(name, nums):
    W = nums[0]
    # state: (mode, counts) with counts for cells (i-1,j)..(i,j)..(i+1,j-1), a window of 2W cells from above the current one
    start = ("first", (0,) * (2 * W))
    def step(state, j):
        mode, c = state
        out = []
        if mode == "done":
            return []
        modes = [mode]
        if j == 0 and mode == "real":
            modes = ["real", "flush"]
        for m in modes:
            if m == "flush":
                if c[W] == 0:                 # nobody may have moved into the virtual row
                    out.append((c[0], ("done" if j == W - 1 else "flush", c[1:] + (0,))))
                continue
            d = c + (0,)
            targets = []
            if mode != "first": targets.append(0)
            if j > 0: targets.append(W - 1)
            if j < W - 1: targets.append(W + 1)
            targets.append(2 * W)
            for t in targets:
                e = list(d); e[t] += 1
                lab = e[0] if mode != "first" else -1
                m2 = "real" if (j == W - 1 and m == "first") else m
                out.append((lab, (m2, tuple(e[1:]))))
        return out
    return automaton(start, step, lambda s: s[0] == "done", cells=W, shift=1, distinct=True)
```

A125422 "Number of base 10 circular n-digit numbers with adjacent digits differing by 7 or less." (offset 0 with a(0)=1; for n=1 the single digit is its own neighbor.)
```python
def model(name, nums):
    base, d = nums[0], nums[1]
    def step(s, j):
        if s is None:
            return [(v, v) for v in range(base)]
        return [(s[0], v) for v in range(base) if abs(v - s[1]) <= d]
    return automaton(None, step, lambda s: s is None or abs(s[0] - s[1]) <= d)
```

Reply with the code block only (or the CANNOT line). Comments in the code should be few and short.
