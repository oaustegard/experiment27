+++
id = "hybrid-code-index--incremental-indexing-exactly-equivalent-full-rebuild-only"
kind = "gotcha"
title = "Incremental indexing is exactly equivalent to a full rebuild only for components that are not fitted on the corpus"
source = "2026:hybrid-code-index"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3031"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Incremental indexing is exactly equivalent to a full rebuild only for
  components that are not fitted on the corpus.** Content-hash chunk reuse gave a
  **bit-identical** matrix (max abs delta 0.000e+00) at 0.2 s against a 537 s full
  build — 2735x — because the encoder is per-chunk independent and remex
  quantization is data-oblivious. **BM25 breaks this**: IDF shifts for every term
  whenever any document is added, so the lexical arm must be refit wholesale
  (affordable at 5.2 s, but not incrementalizable). Same for PCA, k-means, ITQ,
  and PQ codebooks. Before building an incremental path, ask which components
  depend on corpus statistics — those are the ones where "incremental" silently
  means "approximate". Note also what incremental does *not* fix: a **committed**
  index is a binary blob stored whole per commit (1.00 MB codes + 6.36 MB
  postings here, ~1.5 GB of history at 200 rebuilds), so cheap rebuilds and cheap
  history are separate problems with separate fixes.
  (`hybrid-code-index/hcindex.py::incremental`)
