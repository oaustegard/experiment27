+++
id = "potion-code-quant--static-token-table-does-not-become-query"
kind = "gotcha"
title = "A static token table does not become a query-side substitute for the transformer that built an index"
source = "2026:potion-code-quant"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3310"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A static token table does not become a query-side substitute for the
  transformer that built an index.** Model2Vec distillation with `pca_dims=None`
  stays in the teacher's basis in name only: every distilled bekko-a8m vector
  shares a 0.957 common component, cosine to the teacher is 0.26, and r@5
  against the teacher's index is 0.017. Ridge-fitting the table to the teacher's
  own sentence vectors (bag-of-tokens X, teacher Y, no intercept) is the better
  route and still recovers only about half the teacher's recall against the
  teacher's index (bekko 0.36 vs 0.60 r@5; SPECTER2 0.29 vs 0.65 r@10 on the
  remax 1-bit index). (`potion-code-quant/RESULTS.md`)
