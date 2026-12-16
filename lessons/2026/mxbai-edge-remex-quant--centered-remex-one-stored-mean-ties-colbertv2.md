+++
id = "mxbai-edge-remex-quant--centered-remex-one-stored-mean-ties-colbertv2"
kind = "gotcha"
title = "Centered remex (one stored mean) ties ColBERTv2/PLAID residual compression (K = 8–16k centroids) at 2 and 4 bits, with 2 B/token and the centroid table fewer"
source = "2026:mxbai-edge-remex-quant"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3181"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Centered remex (one stored mean) ties ColBERTv2/PLAID residual compression
  (K = 8–16k centroids) at 2 and 4 bits, with 2 B/token and the centroid table
  fewer.** 2-bit: −0.001 [−0.013, +0.011] SciFact, +0.004 [−0.004, +0.011]
  NFCorpus. At 1 bit PLAID leads on SciFact (+0.029 [+0.009, +0.049]) and ties
  on NFCorpus. RSLM's residual-vs-centroid result (memory e0fc3c57) predicts the
  1-bit gap: K=1 is the degenerate case. (`mxbai-edge-remex-quant/RESULTS.md` finding 3)
