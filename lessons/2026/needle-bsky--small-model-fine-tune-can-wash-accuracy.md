+++
id = "needle-bsky--small-model-fine-tune-can-wash-accuracy"
kind = "gotcha"
title = "A small-model fine-tune can be a wash on accuracy and still cost you the calibration head — check whether your serving stack keeps the head before spending the compute"
source = "2026:needle-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2729"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A small-model fine-tune can be a wash on accuracy and still cost you the
  calibration head — check whether your serving stack keeps the head before
  spending the compute.** Cactus documents that fine-tuning does not update
  Needle's confidence head, so a tuned agent reports `confidence: None` and warns
  once at construction. Measured: 800 templated rows, LoRA r16, 3 epochs, ~2 h of
  4-core CPU moved routable top-1 from 0.611 to 0.667 (paired McNemar **p=1.0**),
  regressed off-topic refusal from 0.625 to 0.375, and left the two weakest
  categories — both explicitly covered by the training templates — at exactly
  their base scores. The gate it removed was worth more than the accuracy it did
  not add. (`needle-bsky/RESULTS.md`)
