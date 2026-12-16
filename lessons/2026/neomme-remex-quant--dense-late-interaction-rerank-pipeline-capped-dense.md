+++
id = "neomme-remex-quant--dense-late-interaction-rerank-pipeline-capped-dense"
kind = "gotcha"
title = "A dense→late-interaction rerank pipeline is capped by the dense head's R@100, and quantizing the rerank stage is free"
source = "2026:neomme-remex-quant"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3157"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A dense→late-interaction rerank pipeline is capped by the dense head's
  R@100, and quantizing the rerank stage is free.** NeoMME on SciFact: full
  late scan 0.7198; dense fp32 top-100 → late fp32 rerank 0.6854 (dense R@100
  0.864 vs late 0.943). Swapping the reranker's tokens to remex 1-bit costs
  −0.005 [−0.018, +0.007] on top. A full scan over 1-bit tokens (5.1 KB/doc)
  beats the all-fp32 pipeline (168 KB/doc). Widen the candidate set before
  spending bytes on reranker precision. (`neomme-remex-quant/RESULTS.md`)
