+++
id = "needle-bsky--grammar-constrained-router-s-confidence-head-scores"
kind = "gotcha"
title = "A grammar-constrained router's confidence head scores the whole call, so an optional argument you declared but the query never licensed poisons the score of an otherwise-correct routing decision"
source = "2026:needle-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2762"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A grammar-constrained router's confidence head scores the whole call, so an
  optional argument you declared but the query never licensed poisons the score
  of an otherwise-correct routing decision.** Cactus Needle 2 emitted
  `get_user_posts(handle='pfrazee.com', limit=10)` for "what has pfrazee.com
  been posting lately" — right tool, right handle, invented `limit` — at
  confidence **0.0004**. Dropping every non-required argument from the same 18
  schemas cut the invented-argument rate from 0.518 to 0.222 and raised mean
  confidence on correct calls from 0.309 to 0.584, which is the difference
  between a gate that can trade coverage for precision (38% coverage at 0.762,
  20% at 0.909, 13% at 1.000) and one that reaches high precision only by
  keeping one call in fifty. Routing accuracy itself barely moved (p=0.11), so
  the reason to trim arity is the **gate**, not the accuracy. Declare only the
  arguments you need the model to fill. (`needle-bsky/RESULTS.md`)
