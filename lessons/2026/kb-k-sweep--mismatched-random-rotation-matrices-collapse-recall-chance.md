+++
id = "kb-k-sweep--mismatched-random-rotation-matrices-collapse-recall-chance"
kind = "gotcha"
title = "Mismatched random rotation matrices collapse recall to chance"
source = "2026:kb-k-sweep"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3324"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Mismatched random rotation matrices collapse recall to chance**, not
  graceful degradation. Two *different* valid orthogonal projections on doc vs
  query side flip ~50% of sign bits: recall 0.78 → 0.005. Only int8-rounding of
  the *same* matrix is safe (0.24% bit-flip). Any cross-language/cross-process
  LSH scheme must generate the matrix bit-identically. (`kb-k-sweep/RESULTS.md`
  Part 7)
