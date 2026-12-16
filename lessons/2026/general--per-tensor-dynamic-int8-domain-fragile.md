+++
id = "general--per-tensor-dynamic-int8-domain-fragile"
kind = "gotcha"
title = "Per-tensor dynamic int8 is domain-fragile"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3330"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Per-tensor dynamic int8 is domain-fragile.** Fine on tech text (0.83
  cosine-preserving R@5), collapsed on medical abstracts (0.445 per-doc cosine
  to fp32). Blockwise int4 stayed at 0.975 across both *while being smaller*. A
  single-domain smoke test hides this. (`jina-int8-remax_kb/RESULTS.md`)
