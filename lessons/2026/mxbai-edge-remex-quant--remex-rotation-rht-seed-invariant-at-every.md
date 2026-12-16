+++
id = "mxbai-edge-remex-quant--remex-rotation-rht-seed-invariant-at-every"
kind = "gotcha"
title = "remex `rotation=\"rht\"` is seed-invariant at every power-of-two d (remex 0.8.0)"
source = "2026:mxbai-edge-remex-quant"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3230"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **remex `rotation="rht"` is seed-invariant at every power-of-two d (remex 0.8.0).**
  With block size = d, `rht_plan` uses one round, and on the encode path the
  seed's permutation and signs land after the WHT, so rotated vectors are a signed
  permutation of a fixed WHT and the symmetric codebook decodes identically for
  every seed. A seed sweep at d = 64/128/256/1024 with rht measures one rotation;
  use haar for seed floors until remex fixes it. remax floors rounds at 2 and is
  unaffected. (`mxbai-edge-remex-quant/ERRORS.md` #1)
