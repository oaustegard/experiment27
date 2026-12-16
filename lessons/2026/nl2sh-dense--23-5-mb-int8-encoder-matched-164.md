+++
id = "nl2sh-dense--23-5-mb-int8-encoder-matched-164"
kind = "gotcha"
title = "A 23.5 MB int8 encoder matched a 164.5 MB one on a documentation corpus, so artifact size decides an on-device embedder, not retrieval quality"
source = "2026:nl2sh-dense"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3558"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A 23.5 MB int8 encoder matched a 164.5 MB one on a documentation corpus, so
  artifact size decides an on-device embedder, not retrieval quality.**
  all-MiniLM-L6-v2 int8 (23.5 MB) and mdbr-leaf-mt int8 (25.6 MB) scored 0.341
  and 0.311 gold-in-sources against bekko-embedding-v1-a8m's 0.354 at 164.5 MB —
  one to two queries apart on 164, and indistinguishable once fused with BM25
  (0.390 for both leaf and bekko at page level). This is the on-device corollary
  to `bekko-embedding-bench` and `mdbr-leaf-mt-bench`, which ranked the same
  models by retrieval on blog and code corpora: on a corpus this size the
  ranking does not reproduce and the footprint is the whole decision. Measure
  the small model before budgeting for the big one. (`nl2sh-dense/encoders.py`)
