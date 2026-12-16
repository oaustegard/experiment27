+++
id = "gh-mcp-regex-fit--held-out-query-family-written-avoid-training"
kind = "gotcha"
title = "A held-out query family written to avoid the training family's verbs is adversarial toward the schema, not just toward the fitter — check it with a zero-parameter ranker"
source = "2026:gh-mcp-regex-fit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2521"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A held-out query family written to avoid the training family's verbs is
  adversarial toward the schema, not just toward the fitter — check it with a
  zero-parameter ranker.** A BM25 arm over schema text fits nothing, yet dropped
  0.611 -> 0.200 across the two families, a -67% fall against the fitted decision
  list's -76%. Since a zero-parameter ranker cannot overfit, most of that gap is
  a property of the split. Confirmation: **hand-authored queries outscored the
  "held-out" generated ones on every schema-reading arm** (0.405 vs 0.200 BM25,
  0.378 vs 0.260 encoder). Generated held-out families of this construction
  overstate generalisation loss; a zero-parameter baseline separates the split's
  difficulty from the model's failure for the cost of one run.
  (`gh-mcp-regex-fit/bm25_arms.py`)
