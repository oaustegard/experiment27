+++
id = "lateon-pool-remex--sentence-transformers-6-3-loads-pylate-colbert"
kind = "gotcha"
title = "sentence-transformers 6.3 loads PyLate ColBERT checkpoints without PyLate"
source = "2026:lateon-pool-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:855"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **sentence-transformers 6.3 loads PyLate ColBERT checkpoints without PyLate.** `MultiVectorEncoder("lightonai/LateOn")`
  (`from sentence_transformers import MultiVectorEncoder`) reads `pylate.models.Dense.Dense` modules (including
  their residual connections), the document punctuation skiplist and the `[Q]`/`[D]` prefixes, and reproduces the
  model card (SciFact 0.763 vs 0.766). Do not install PyLate alongside: 1.6 pins sentence-transformers 5.3 and
  transformers ≤ 5.3 and downgrades both. (`lateon-pool-remex/encode.py`)
