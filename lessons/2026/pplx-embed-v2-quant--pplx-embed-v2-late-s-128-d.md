+++
id = "pplx-embed-v2-quant--pplx-embed-v2-late-s-128-d"
kind = "gotcha"
title = "pplx-embed-v2-late's 128-d tokens are a narrow cone too; center before any code below 4 bits, and centered remex ties PLAID at every width"
source = "2026:pplx-embed-v2-quant"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3203"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **pplx-embed-v2-late's 128-d tokens are a narrow cone too; center before any
  code below 4 bits, and centered remex ties PLAID at every width.** ‖mean‖/mean‖x‖
  0.945, random-pair cosine 0.892 (SciFact, 0.6B). Plain remex 1-bit −0.206 / −0.145
  (two seeds); centered 2-bit +0.006 / +0.000, centered 1-bit −0.015 / −0.019 against
  fp32 0.7802. Against PLAID K=16,384 at matched residual bits: +0.003 / +0.008 /
  +0.006 at 4/2/1, all CIs spanning zero. The mxbai-edge 1-bit PLAID lead (+0.029)
  did not recur. (`pplx-embed-v2-quant/RESULTS.md` findings 1–3)
