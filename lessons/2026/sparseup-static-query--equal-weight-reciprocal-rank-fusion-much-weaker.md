+++
id = "sparseup-static-query--equal-weight-reciprocal-rank-fusion-much-weaker"
kind = "negative"
title = "Equal-weight reciprocal rank fusion with a much weaker second ranking scores below the stronger ranking alone"
source = "2026:sparseup-static-query"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4388"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
- **Equal-weight reciprocal rank fusion with a much weaker second ranking scores below the stronger ranking alone.**
  Post Search (austegard.com/bsky/post-search/, a search page over Oskar's posts) fused, until 2026-12-12, BM25 over the post text with
  a second BM25 that matched query words against the vocabulary strings of each post's SparseUp terms. In a test of
  240 queries, each written to find one known post, the fusion puts that post in the top 10 less often than text
  BM25 alone (0.913 against 0.967 for keyword queries, 0.763 against 0.892 for natural-language ones); the second
  ranking alone scores 0.758 and 0.688. SparseUp's query encoder shows the same on four BEIR sets: 0.551 macro
  nDCG@10 alone, 0.500 fused with text BM25 (0.427 alone). Two rankings of similar strength do gain: text BM25
  (0.427) and the query's own tokens at weight 1 (0.442) fuse to 0.470. Score each ranking alone before fusing.
  Fusion with a lexical ranking also removes matches by meaning: when the query shares no word with the wanted post, the
  lexical ranking lists 300 other posts, and every post listed by both rankings outscores one listed by a single
  ranking (first place in one list alone is 1/61, 60th in both is 2/120). The SparseUp encoder finds the wanted post
  for 0.481 of such queries alone and 0.008 fused with text BM25. `sparseup-static-query/RESULTS.md`, follow-up sections.
