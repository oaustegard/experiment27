+++
id = "needle-tool-naming--tool-schema-routes-small-model-through-two"
kind = "gotcha"
title = "A tool schema routes a small model through two near-equal channels — the tool's name and its description — and neither alone is enough"
source = "2026:needle-tool-naming"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2663"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A tool schema routes a small model through two near-equal channels — the
  tool's name and its description — and neither alone is enough.** Measured over
  one 18-tool catalogue and 54 queries with a 2x2 of {names opaque
  (`tool_01`..`tool_18`)} x {descriptions replaced by a constant string}: both
  intact **0.611**, names only 0.444, descriptions only 0.407, neither **0.074**
  against a 0.056 chance floor. Deleting either channel is significant (paired
  McNemar **p=0.035** and **p=0.019**); the difference *between* them is 0.037 at
  p=0.82. Against the floor, names are worth 0.370 and descriptions 0.333 while
  both together are worth 0.537, so roughly a quarter of each is carried by the
  other. Budget schema effort across both, and do not assume prose is where the
  routing lives. (`needle-tool-naming/RESULTS.md`)
