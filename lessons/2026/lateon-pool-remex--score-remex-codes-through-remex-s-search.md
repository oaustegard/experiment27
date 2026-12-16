+++
id = "lateon-pool-remex--score-remex-codes-through-remex-s-search"
kind = "gotcha"
title = "Score remex codes through remex's search, not as `q · decode(x)`, or 1-bit results come out about 0.03 low"
source = "2026:lateon-pool-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3269"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Score remex codes through remex's search, not as `q · decode(x)`, or 1-bit results come out about 0.03 low.**
  remex's centered decode and its search estimator are different estimates of the same code; the search divides by
  the expected cosine of a code and ranks better at low bit widths. Unpooled 1-bit LateOn: 0.718 by decode, 0.749
  through `RemexIndex` (SciFact). A bench that decodes once and runs its own MaxSim is convenient, but it is not what
  a remex user gets. Results from experiments that did it (`token-pooling-remex`, `mxbai-edge-remex-quant`,
  `lateon-pool-remex` rounds 1–2) overstate what 1 bit costs. (`lateon-pool-remex/ERRORS.md` #2)
