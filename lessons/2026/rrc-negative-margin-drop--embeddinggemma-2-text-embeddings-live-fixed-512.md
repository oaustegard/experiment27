+++
id = "rrc-negative-margin-drop--embeddinggemma-2-text-embeddings-live-fixed-512"
kind = "gotcha"
title = "EmbeddingGemma 2 text embeddings live in a fixed 512-dim subspace; rotate, don't truncate"
source = "2026:rrc-negative-margin-drop"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1318"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **EmbeddingGemma 2 text embeddings live in a fixed 512-dim subspace; rotate, don't truncate.** The
  text tower's hidden size is 512 and it projects linearly to 768, so every text vector (query or document)
  has rank-512 support: singular values drop 1e4x after rank 512 on 100k Quora docs, and queries have 1e-7
  outside the document span. Dot-product search in the 512 rotated coordinates (basis = top 512 right
  singular vectors of any few thousand vectors, no centring, no renormalising) reproduces the 768-dim top 10
  exactly (1.000), against 0.926 for the Matryoshka prefix at 512. Before compressing any embedding model, check
  its spectrum for this: a projection head wider than the hidden state stores dead dimensions. Centring plus
  renormalising (plain PCA cosine) cost 0.12 nDCG@10 here, so score uncentred. (`rrc-negative-margin-drop/span512.py`)
