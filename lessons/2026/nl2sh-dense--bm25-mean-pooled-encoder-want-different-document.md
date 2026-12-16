+++
id = "nl2sh-dense--bm25-mean-pooled-encoder-want-different-document"
kind = "gotcha"
title = "BM25 and a mean-pooled encoder want different document lengths, so fuse after aggregating to entities rather than forcing one granularity"
source = "2026:nl2sh-dense"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3525"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **BM25 and a mean-pooled encoder want different document lengths, so fuse
  after aggregating to entities rather than forcing one granularity.** Moving a
  shell-documentation corpus from 31,169 example-level chunks to the 6,397 pages
  they came from moved BM25 **+0.061** gold-in-sources and the three dense arms
  +0.012, **−0.054** and +0.006. The mechanism is not subtle — a longer document
  gives BM25 more terms to match and its length normalization absorbs the cost,
  while a mean-pooled vector averages the one passage that matched into the ten
  that did not. A mixed arm is expressible because fusion happens *after* each
  arm aggregates to the entity being ranked: a page and a chunk are not the same
  object and cannot be fused as documents, but "the score this arm gives utility
  `u`" is. Measured, page-BM25 with chunk-dense was the best cell for the model
  whose dense arm lost from pages (0.366 vs 0.341) and an exact tie for the one
  that was indifferent (0.378) — directionally right, p = 0.45 at n=164, and free
  to adopt because both caches already exist.
  (`nl2sh-dense/coarse_to_fine.py`)
