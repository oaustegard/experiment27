+++
id = "hyparam-survey--guard-1-bit-index-against-degenerate-sign"
kind = "gotcha"
title = "Guard a 1-bit index against degenerate sign codes before trusting it"
source = "2026:hyparam-survey"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3640"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Guard a 1-bit index against degenerate sign codes before trusting it.**
  Embeddings whose components are all non-negative produce near-identical sign
  codes, phase-1 ranking becomes near-random, and no amount of rerank repairs
  it. hypvector samples 4096 rows, measures expected pairwise Hamming, and
  refuses the binary path below `dim/16` (healthy mixed-sign embeddings measure
  0.3–0.5 of dimension). Centering before taking signs mitigates this but does
  not detect it. (`hyparam-survey/README.md`)
