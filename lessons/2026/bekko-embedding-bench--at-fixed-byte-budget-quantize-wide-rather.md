+++
id = "bekko-embedding-bench--at-fixed-byte-budget-quantize-wide-rather"
kind = "gotcha"
title = "At a fixed byte budget, quantize wide rather than truncate narrow"
source = "2026:bekko-embedding-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3129"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **At a fixed byte budget, quantize wide rather than truncate narrow.**
  Matryoshka truncation and scalar quantization are orthogonal axes, and on a
  179-chunk retrieval task they are *not* equally good ways to spend bytes:
  remex d=384 @ 2-bit costs **96 B at R@10 0.609** against full fp32 d=384's
  **1536 B at 0.598** — 16x smaller and not worse — while remex d=384 @ 1-bit
  matches fp32-truncated-to-128 at **48 B vs 512 B**. Truncation lost at every
  budget compared. Keep the coordinates, drop the bits.
  (`bekko-embedding-bench/RESULTS.md`)
