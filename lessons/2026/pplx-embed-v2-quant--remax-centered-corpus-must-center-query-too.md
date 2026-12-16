+++
id = "pplx-embed-v2-quant--remax-centered-corpus-must-center-query-too"
kind = "gotcha"
title = "remax on a centered corpus must center the query too"
source = "2026:pplx-embed-v2-quant"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3210"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **remax on a centered corpus must center the query too.** A sign code carries no
  residual length, so an uncentered float query scores μ·ŝ noise: nDCG@10 0.06.
  Centered query: k=2 −0.004, k=4 −0.000; k=1 swings 0.03–0.05 between seeds where
  centered remex 1-bit swings 0.004. (`pplx-embed-v2-quant/ERRORS.md` #1, finding 4)
