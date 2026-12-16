+++
id = "lowbit-scan-crossover--fit-t-b-n-before-reporting-crossover"
kind = "gotcha"
title = "Fit `t = a + b·n` before reporting a crossover — a scale gate and a constant term look identical from two data points"
source = "2026:lowbit-scan-crossover"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4144"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Fit `t = a + b·n` before reporting a crossover — a scale gate and a
  constant term look identical from two data points.** Any linear scan is
  `t(n) = a + bytes_per_candidate·n / (bandwidth·efficiency)`, where `n` enters
  only as a multiplier on the linear term, identically for every kernel. So
  **two kernels can cross only if at least one has `a > 0`**; with `a ≈ 0` on
  both sides the ratio is constant and no corpus size flips the ordering. A
  reported crossover is then an artifact of the two `n` values that bracket it.
  `lowbit-scan-crossover/fit.py` is the check. It found that `dab41dd6`'s
  "compression is SCALE-GATED below ~150k rows" fits `4.108 ms + 32.40 ns·n`
  while the same numpy expression on another machine fits `−0.78 ms +
  33.98 ns·n` — **per-row costs agreeing to 5%, so the entire gate was the
  4.1 ms constant**, and `n* = a/(b_f32 − b_ham)` reproduces the reported gate
  at ~68,000. `n*` is meaningful only inside the fitted range. When `a > 0`, the
  constant *is* the finding, and it belongs to the harness, not the corpus.
