+++
id = "erdos-gyarfas--6-plausible-speed-hack-filter-can-silently"
kind = "method"
title = "6. A plausible speed-hack filter can silently exclude the target"
source = "2026:erdos-gyarfas"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:372"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
### 6. A plausible speed-hack filter can silently exclude the target

- `erdos-gyarfas/README.md` — restricting to girth ≥ 5 shrank the order-26
  search 60-fold and returned nothing; all 27 actual extremal graphs have
  girth 3. Before adding a structural pre-filter for speed, check explicitly
  that it cannot exclude the object class you want.
