+++
id = "sparseup-static-query--static-per-token-table-does-not-replace"
kind = "negative"
title = "A static per-token table does not replace a SPLADE-style query encoder, because most of an encoded query is context-dependent expansion"
source = "2026:sparseup-static-query"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4381"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
- **A static per-token table does not replace a SPLADE-style query encoder, because most of an encoded query is context-dependent
  expansion.** SparseUp v2, a SPLADE-style retriever on ModernBERT-base, puts 32% of a query's squared weight (12% of its terms) on the query's own tokens. Replacing the query
  encoder by averaged per-token rows (12 terms each, max over tokens, fitted on 200,000 MS MARCO queries) or by one averaged weight per
  token loses 0.09 macro nDCG@10 on SciFact/NFCorpus/FiQA/ArguAna (0.459 against 0.551); the query's own tokens at weight 1 lose 0.11. Query vectors built
  from the rows reach cosine 0.79 to the encoder on held-out MS MARCO queries and 0.39 to 0.63 on the test sets, where 13% to 38% of query tokens were seen
  fewer than 5 times in fitting. Weighting those tokens by IDF in place of 1 costs a further 0.010, since the document weights already carry term importance. A table trained with a retrieval loss
  (Li-LSR, arXiv 2505.01452) was not tried. (`sparseup-static-query/RESULTS.md`)
