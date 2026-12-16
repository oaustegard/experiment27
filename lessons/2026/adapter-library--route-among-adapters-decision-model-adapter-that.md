+++
id = "adapter-library--route-among-adapters-decision-model-adapter-that"
kind = "gotcha"
title = "Route among adapters with a decision-model adapter that reads their descriptions, and don't split a task into sub-topic adapters that share its questions"
source = "2026:adapter-library"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2198"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Route among adapters with a decision-model adapter that reads their descriptions, and don't split a
  task into sub-topic adapters that share its questions.** On 12 Typed Decisions families (3 per
  workflow), a LoRA router on frozen Ettin-17m with one described option per adapter plus `none` routed
  0.907 vs 0.853 for kNN over state embeddings, and 0.678 vs 0.515 on invoices, where the family must be
  inferred from numbers. It sent 0.66 of an unseen family's cases to that family from the description
  alone, more than kNN given 4 examples (0.29 at 1-NN), but other routing fell 0.09. P(none) is a usable
  gap score (AUROC 0.79) and a poor decision (10% of unseen-family cases). Sub-topic adapters cost 0.065
  against the whole-task adapter even with perfect routing. (`adapter-library/RESULTS.md` round 4)
