+++
id = "embeddinggemma2-webgpu-tail--matryoshka-truncation-can-free-ndcg-still-cost"
kind = "gotcha"
title = "Matryoshka truncation can be free for nDCG and still cost nearest-neighbour recall"
source = "2026:embeddinggemma2-webgpu-tail"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1312"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Matryoshka truncation can be free for nDCG and still cost nearest-neighbour recall.** EG2 at
  512 of 768 dims was within 0.001 nDCG@10 on SciFact/NFCorpus (`embeddinggemma2-remex-quant`), but
  on 100k Quora vectors exact 512-dim search keeps only 0.926 of the 768-dim top 10, and 2-bit remex
  codes at 512 recall 0.874 against 0.915 at 768 (−0.041, CI ±0.006). Measure the metric the use
  case needs: labels for search quality, the full-width neighbours for an ANN index that must agree
  with its float version. (`embeddinggemma2-webgpu-tail/run/eval_512.py`)
