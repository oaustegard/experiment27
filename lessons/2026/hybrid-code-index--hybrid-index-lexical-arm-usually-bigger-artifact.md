+++
id = "hybrid-code-index--hybrid-index-lexical-arm-usually-bigger-artifact"
kind = "gotcha"
title = "In a hybrid index the lexical arm is usually the bigger artifact"
source = "2026:hybrid-code-index"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2865"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **In a hybrid index the lexical arm is usually the bigger artifact.** BM25
  postings for `remax` are 245 KB against 93 KB of remex 2-bit dense codes — 2.6x
  — and postings scale with *vocabulary*, not chunk count, so a corpus with
  hashes, IDs or floats in it explodes them (138,685 terms / 6.36 MB on a
  JSON-heavy corpus where the dense side stayed at 1 MB). If an index is too
  large, look at the lexical side first; the intuition that embeddings are the
  expensive part is wrong here. **Correction to an earlier version of this entry:** BM25 *is*
  incrementalizable. Its idf is derived at query time from `len(postings[t])`
  and `n`, so there is nothing precomputed to invalidate when a document is
  added or dropped; the only reusable work is tokenization, cacheable by content
  hash. The point stands anyway for a different reason — fitting BM25 is 0.3 s
  against a 36 s dense encode, under 1% of build time, so it is not where
  incremental effort pays.
  (`hybrid-code-index/RESULTS.md`)
