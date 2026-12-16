+++
id = "bekko-embedding-bench--assign-strata-measured-property-not-remembered-label"
kind = "gotcha"
title = "Assign strata by a measured property, not a remembered label"
source = "2026:bekko-embedding-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4277"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Assign strata by a measured property, not a remembered label.** Splitting
  benchmark instances into identifier-rich/-poor by *running the extractor and
  seeing what it recovers* produced a cleaner split than the hand labels would
  have, and is reproducible: the deciding instance yields literally zero
  code-shaped tokens because it argues its bug in prose and points at code by
  line-number URL. (`bekko-embedding-bench`)
