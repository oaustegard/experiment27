+++
id = "hyparam-survey--binary-then-rerank-retriever-candidate-budget-recall"
kind = "gotcha"
title = "In a binary-then-rerank retriever, the candidate budget is the recall curve; widening the cluster probe does nothing"
source = "2026:hyparam-survey"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3630"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **In a binary-then-rerank retriever, the candidate budget is the recall
  curve; widening the cluster probe does nothing.** Measured on 50k synthetic
  384-dim vectors against hypvector's own exact scan: scanning all 112 clusters
  instead of the default 28 moved recall@10 from 50% to 49% at
  `rerankFactor: 10`, and from 86% to 82% at 50, at 2.4x the time. Raising
  `rerankFactor` alone walked 50% → 64% → 86% → 93%. Probing wider only admits
  more Hamming ties competing for the same fixed budget. Sizing prior is
  `rerankFactor ≈ max(10, N/3000)`; a constant over-fetch is wrong at any scale
  it was not tuned for. (`hyparam-survey/hypvector_probe.mjs`)
