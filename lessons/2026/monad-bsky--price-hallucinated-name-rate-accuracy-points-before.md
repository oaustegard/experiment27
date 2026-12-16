+++
id = "monad-bsky--price-hallucinated-name-rate-accuracy-points-before"
kind = "gotcha"
title = "Price a hallucinated-name rate in accuracy points before building a grammar for it"
source = "2026:monad-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2592"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Price a hallucinated-name rate in accuracy points before building a grammar
  for it.** Fine-tuned Monad invented undeclared tool names on 14.5% of queries,
  but snapping them to the nearest declared name by edit distance fixed only two
  queries (+3.7 points): most invented names sat on queries that were misrouted
  anyway. A constrained decoder is still the right call for other reasons —
  malformed output, unbounded values — but the accuracy it recovers can be a
  fraction of the violation rate. (`monad-bsky/synergy.py`)
