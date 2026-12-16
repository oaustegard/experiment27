+++
id = "general--semantic-scholar-unauthenticated-batch"
kind = "gotcha"
title = "Semantic Scholar unauthenticated batch"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1784"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Semantic Scholar unauthenticated batch** works to ~1–2k papers with backoff;
  intolerable at 1.9M scale. Citations/references GETs are throttled ~50s per
  fail.
