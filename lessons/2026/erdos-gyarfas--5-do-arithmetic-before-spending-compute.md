+++
id = "erdos-gyarfas--5-do-arithmetic-before-spending-compute"
kind = "method"
title = "5. Do the arithmetic before spending the compute"
source = "2026:erdos-gyarfas"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:363"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
### 5. Do the arithmetic before spending the compute

- `ms13-campaign/NOGOS.md` NG-14 — counted census size × canonicalization cost ×
  measured rate for k=4, concluded ~2,070 h, never launched it.
- `erdos-gyarfas/README.md` — `nauty-geng` + filter ran at 145 graphs/sec;
  `snarkhunter`, which constructs cubic graphs directly, ran the same pipeline
  at 385,000/sec. **2,600×.** Check for a specialised generator before writing
  a filter over a general one.
