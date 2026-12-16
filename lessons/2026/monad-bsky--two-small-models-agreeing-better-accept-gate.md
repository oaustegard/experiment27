+++
id = "monad-bsky--two-small-models-agreeing-better-accept-gate"
kind = "gotcha"
title = "Two small models agreeing is a better accept-gate than one model's calibrated confidence head, at the same coverage"
source = "2026:monad-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2573"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Two small models agreeing is a better accept-gate than one model's
  calibrated confidence head, at the same coverage.** Cactus Needle's two-stage
  router and a fine-tuned Monad independently naming the same tool were right
  **0.880** of the time over **0.455** coverage; Needle's own confidence head
  reached only 0.741 at 0.491 coverage and needed to drop to 0.236 coverage to
  match 0.846. The signals compose — agreement plus confidence ≥ 0.4 gives 0.929
  at 0.255. Two properties make this worth reaching for: agreement needs **no
  confidence head**, which matters because fine-tuning destroys Needle's, and the
  two signals are close to independent (a post-hoc score over one model's logits
  versus a second model trained on different data under a different objective).
  The cost is running both models — 11x latency here — so it suits batch or
  high-stakes calls, not a phone. (`monad-bsky/synergy.py`)
