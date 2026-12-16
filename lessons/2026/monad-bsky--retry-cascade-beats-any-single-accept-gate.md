+++
id = "monad-bsky--retry-cascade-beats-any-single-accept-gate"
kind = "gotcha"
title = "A retry cascade beats any single accept-gate on the coverage/precision frontier"
source = "2026:monad-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2548"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A retry cascade beats any single accept-gate on the coverage/precision
  frontier.** Accepting on Needle's own confidence first, then on
  Needle/Monad agreement, then escalating, gave **0.613 coverage at 0.842
  precision** where the confidence gate alone gave 0.323 at 0.800 and agreement
  alone 0.435 at 0.889. Different tiers accept on different evidence, so the
  cascade keeps queries a single threshold discards. A third tier that re-asks
  with a rewritten query added 1–3 queries out of 24 and lowered precision.
  (`monad-bsky/cascade.py`)
