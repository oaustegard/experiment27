+++
id = "needle-bsky--4-core-container-background-trainer-inflates-every"
kind = "gotcha"
title = "On a 4-core container, a background trainer inflates every concurrent latency measurement by an order of magnitude"
source = "2026:needle-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1545"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **On a 4-core container, a background trainer inflates every concurrent
  latency measurement by an order of magnitude.** A five-tool Needle turn
  measured 284 ms alone and 3,644 ms with a LoRA fine-tune running — same code,
  same schema. Accuracy is unaffected where decoding is deterministic, so
  correctness arms can share the box; timing arms cannot. Record what else was
  running when a latency number was taken. (`needle-bsky/ERRORS.md` #6)
