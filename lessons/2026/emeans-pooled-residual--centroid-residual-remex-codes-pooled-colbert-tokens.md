+++
id = "emeans-pooled-residual--centroid-residual-remex-codes-pooled-colbert-tokens"
kind = "gotcha"
title = "Centroid-residual remex codes on pooled ColBERT tokens buy back about one bit at 1 bit; at 2 bits the gain is smaller and mostly not significant; at similar size, table counted, they tie"
source = "2026:emeans-pooled-residual"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2370"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Centroid-residual remex codes on pooled ColBERT tokens buy back about one bit at 1 bit; at 2 bits the gain is smaller and mostly not significant; at similar size, table counted, they tie.** LateOn, Ward pooling at factor 4/2, K = 1,024–16,384: +0.014 to +0.021 nDCG@10 at 1 bit on SciFact, +0.010 to +0.015 on NFCorpus (10 of 12 CIs clear), against the single-mean baseline; +0.006 to +0.014 at 2 bits on SciFact (1 of 6 CIs clear), ~0 on NFCorpus. The fp16 table is 809 / 1,155 B per document at K = 16k on 5.2k / 3.6k docs; pf4 1-bit residual vs pf4 2-bit single mean: SciFact 2,299 vs 2,314 B, +0.005 [−0.007, +0.017]; NFCorpus 2,693 vs 2,389 B, −0.004 [−0.011, +0.003]. Per-token bytes alone (codes, two scalars, cell id) are 36% fewer, so the residual route needs a corpus large enough to amortize the table (not measured). (`emeans-pooled-residual/RESULTS.md` findings 1–3)
