+++
id = "remax-hamming-speedup--sumaxis-1-over-narrow-inner-axis-bottleneck"
kind = "gotcha"
title = "`.sum(axis=1)` over a narrow inner axis is the bottleneck in packed-code scans, not the popcount — store bit planes instead"
source = "2026:remax-hamming-speedup"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4159"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **`.sum(axis=1)` over a narrow inner axis is the bottleneck in packed-code
  scans, not the popcount — store bit planes instead.** In
  `np.bitwise_count(C ^ q).sum(axis=1)` (the kernel `Portable code` records
  above from `remax-hamming-speedup`), `np.bitwise_count` runs at 14.7 GB/s and
  `.sum(axis=1)` over a 4-wide axis at **1.9 GB/s** — 62% of the kernel. numpy's
  per-row pairwise-reduction overhead is fixed, so the damage scales inversely
  with code width: 1.20 GB/s at 4 words/row (k=256) vs 3.33 GB/s at 32 words/row
  (d=512·k=4). Storing the W words as W contiguous **columns** turns the row
  reduction into W−1 whole-array adds: **5.2x at k=256, 2.4x at d=512·k=4**,
  pure numpy. Two consequences: a kernel benchmarked at one code width does not
  transfer to another (this is how `dab41dd6` and `remax-hamming-speedup` reached
  opposite verdicts on the same idiom), and "pure numpy already beats BLAS so a
  compiled kernel is unnecessary" was measured against the wrong numpy — the
  compiled kernel is 37x over BLAS warm and 19x cold, against the idiom's 1.7x.
