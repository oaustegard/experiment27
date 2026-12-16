+++
id = "ettin-span256-remex--ship-changed-last-layer-small-file-beside"
kind = "gotcha"
title = "Ship a changed last layer as a small file beside the model, not as a second model"
source = "2026:ettin-span256-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1341"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Ship a changed last layer as a small file beside the model, not as a second model.** Four site pages share one
  11.6 MB Ettin `model.onnx`, and only one of them wanted the 256-dim fold. A 262 KB float32 head file plus an engine
  option that appends it to the weight bytes and repoints the last matmul gave that page 256 dims with the other
  three untouched (their vectors bit-identical to before) and no second copy for browsers to cache. Use the exact
  fold of the shipped head in float32 for this: then every folded vector is the old vector times one fixed
  orthonormal matrix, so stored 768-dim artifacts convert without re-embedding. (`ettin-span256-remex` round 2,
  `run/site_fold.py`)
