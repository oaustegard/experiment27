+++
id = "emeans-residual--control-that-compares-two-float-paths-through"
kind = "gotcha"
title = "A control that compares two float paths through a quantizer must tolerate boundary flips, and a high percentile does not"
source = "2026:emeans-residual"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2371"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A control that compares two float paths through a quantizer must tolerate boundary flips, and a high percentile does not.** Rotating a float64-derived direction against a float32 one put 7 to 39 rows per 100,000 on the other side of a code-cell boundary; each such row differs for every query, so a 99.99th-percentile threshold fails as soon as ten rows differ. Test the median difference, the share of rows that differ at all, and the downstream metric. (`emeans-residual/ERRORS.md` #1)
