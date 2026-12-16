+++
id = "embeddinggemma2-remex-quant--single-vector-model-matryoshka-can-still-lose"
kind = "gotcha"
title = "A single-vector model with Matryoshka can still lose to quantizing at full width; measure where its free truncation ends"
source = "2026:embeddinggemma2-remex-quant"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3221"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A single-vector model with Matryoshka can still lose to quantizing at full width;
  measure where its free truncation ends.** EmbeddingGemma 2 (768-d, text-only, SciFact /
  NFCorpus): fp32 768→512 costs +0.000 / −0.001, so d=512 and d=768 tie at matched bytes;
  768→256 costs −0.013 / −0.020 and →128 −0.056 / −0.065, and remex centered 4-bit d=768
  (384 B) beats fp32 d=128 (512 B) by +0.057 / +0.066. Corpus-mean norm 0.85 / 0.87:
  centering adds +0.019 / +0.017 at 1 bit, nothing at 2+. At 1 bit, ST binary with a
  float query (sign of raw coordinates, no rotation, no mean) ties centered remex
  (−0.011 [−0.028, +0.007] / −0.001); plain remex 1-bit and uncentered remax k=1 trail.
  (`embeddinggemma2-remex-quant/RESULTS.md` findings 1–4)
