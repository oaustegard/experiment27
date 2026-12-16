+++
id = "bekko-embedding-bench--quantization-ladder-measured-one-corpus-does-not"
kind = "method"
title = "A quantization ladder measured on one corpus does not transfer by assumption — but on this pair it did, and got *stronger* on the harder task"
source = "2026:bekko-embedding-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:138"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
- **A quantization ladder measured on one corpus does not transfer by
  assumption — but on this pair it did, and got *stronger* on the harder task.**
  The byte/quality ladder here was first run on 179 blog chunks by
  self-retrieval, where remex 1-bit @48 B vs Matryoshka d=64 @256 B was
  directionally right but **not significant** (p=0.169). Re-run over 11,380
  scikit-learn AST chunks and scored on a real NL->file task (n=59), the same
  comparison is **+0.087, 12 wins to 3, p=0.035** — supported. Two things
  generalize: **quantize wide rather than truncate narrow** held on both
  distributions, and **2-bit at 96 B is statistically indistinguishable from an
  uncompressed 1536 B vector** on both. One caveat that only the code run
  exposed: **1-bit is not free** — it loses to full fp32 by a real margin
  (0 wins to 8, p=0.008), so the sweet spot is 2-bit, not 1-bit.
  (`bekko-embedding-bench/RESULTS.md`)
