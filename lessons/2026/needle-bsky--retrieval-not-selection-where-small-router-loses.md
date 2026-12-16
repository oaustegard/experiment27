+++
id = "needle-bsky--retrieval-not-selection-where-small-router-loses"
kind = "gotcha"
title = "Retrieval, not selection, is where a small router loses most of its accuracy"
source = "2026:needle-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2796"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Retrieval, not selection, is where a small router loses most of its
  accuracy.** Giving each query its own five-tool catalogue containing the right
  answer lifted routable top-1 from 0.611 to 0.778 (tuned-min) and 0.704 to
  0.815 (tuned) over the same 54 queries — roughly a third of the remaining
  errors were the right tool never entering the context. If a router
  underperforms, measure the oracle-retrieval arm before rewriting the selector's
  prompts. (`needle-bsky/oracle.py`)
