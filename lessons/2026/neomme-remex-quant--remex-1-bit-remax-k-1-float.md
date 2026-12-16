+++
id = "neomme-remex-quant--remex-1-bit-remax-k-1-float"
kind = "gotcha"
title = "remex 1-bit and remax k=1 with a float query are the same code up to the rotation draw; their gap is the single-seed noise floor"
source = "2026:neomme-remex-quant"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3164"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **remex 1-bit and remax k=1 with a float query are the same code up to the
  rotation draw; their gap is the single-seed noise floor.** On unit-norm input
  remex at 1 bit decodes to ±c in rotated space and remax asym scores the float
  query against ±1 — identical rankings under an identical rotation. With
  independent RHT seeds they landed 0.006 apart on NeoMME's dense head (remax
  ahead) and 0.012 apart on its token head (remex ahead), CIs spanning zero.
  Treat a single-seed 1-bit comparison inside ±0.02 nDCG@10 on 300 SciFact
  queries as unresolved. (`neomme-remex-quant/RESULTS.md`)
