+++
id = "mxbai-edge-remex-quant--measure-centering-predictor-before-quantizing-token-head"
kind = "gotcha"
title = "Measure the centering predictor before quantizing a token head; a shared mean can make plain low-bit codes collapse"
source = "2026:mxbai-edge-remex-quant"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3172"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Measure the centering predictor before quantizing a token head; a shared
  mean can make plain low-bit codes collapse.** mxbai-edge-colbert-v0-32m's 64-d
  tokens have corpus-mean norm 0.94 and random-pair cosine 0.88 (0.01 after
  centering). Plain remex 1-bit costs −0.18 / −0.16 nDCG@10 (SciFact / NFCorpus)
  where NeoMME's 128-d tokens cost −0.013; remex `mean=corpus_mean(T)` recovers
  +0.12 / +0.14 at 1 bit and brings 2-bit to −0.014 / −0.003. The ±0.02 1-bit
  seed floor above does NOT transfer: uncentered 1-bit swung 0.108 between two
  haar seeds on mxbai (centered: 0.008). `‖mean‖ / mean‖x‖` is one line of numpy
  and decides it. (`mxbai-edge-remex-quant/RESULTS.md` findings 1–2)
