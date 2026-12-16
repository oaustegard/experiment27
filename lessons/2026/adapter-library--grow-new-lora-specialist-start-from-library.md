+++
id = "adapter-library--grow-new-lora-specialist-start-from-library"
kind = "gotcha"
title = "To grow a new LoRA specialist, start it from the library's merged delta, not from zero"
source = "2026:adapter-library"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2220"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **To grow a new LoRA specialist, start it from the library's merged delta, not from zero.** On
  Ettin-17m and Typed Decisions, the mean of three other workflows' `B·A` deltas, SVD-cut to rank 8,
  plus their averaged heads gave 0.671 on an unseen workflow from 64 labels, against 0.576 from zero
  and 0.610 for a full fine-tune. The same merge used *as a model* with no labels scored 0.258–0.402,
  below prior: the merge is a good initialization and a bad predictor. (`adapter-library/RESULTS.md`)
