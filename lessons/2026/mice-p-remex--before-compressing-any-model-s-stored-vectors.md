+++
id = "mice-p-remex--before-compressing-any-model-s-stored-vectors"
kind = "gotcha"
title = "Before compressing any model's stored vectors, find what the model reads from them; FastPLAID assumes unit-norm input and does not check"
source = "2026:mice-p-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3187"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Before compressing any model's stored vectors, find what the model reads from them;
  FastPLAID assumes unit-norm input and does not check.** MICE-P stores
  `doc_compress(normalize(center(h)))`, 128-d vectors of norm 0.43-0.47, and reads them only
  through `LayerNorm(W_up x)` (no bias), so their scale carries nothing. FastPLAID's centroids
  are unit-norm, its residual is `x - c` on the raw input, and its decode re-normalises, so
  every residual spends its 2 bits on a ~0.54 offset along the centroid. L2-normalising
  before indexing cut MICE-P's 2-bit nDCG@10 loss from -0.031 to -0.018 (401 queries).
  Coding the residual from the same centroid with remex (unit direction + fp16 length,
  38 B/token) instead of per-dimension quantile buckets removed it: -0.001 [-0.006, +0.005],
  and ranking Spearman vs fp32 >= 0.989 against PLAID 4-bit's 0.962-0.977. FastPLAID's
  default k-means runs 4 iterations; match it when re-implementing. (`mice-p-remex/RESULTS.md` findings 1-2)
