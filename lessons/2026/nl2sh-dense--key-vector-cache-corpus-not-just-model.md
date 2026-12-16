+++
id = "nl2sh-dense--key-vector-cache-corpus-not-just-model"
kind = "gotcha"
title = "Key a vector cache on the corpus, not just on the model and the settings"
source = "2026:nl2sh-dense"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3481"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Key a vector cache on the corpus, not just on the model and the settings.**
  A cache named `chunks_{model}_{granularity}.npy` served an enriched 6,397-row
  corpus and a plain 6,397-row corpus from the same file, and the row-count guard
  passed because the counts match by construction. Caught before it produced a
  number; it would have been silent and permanent if it had not been. This is the
  cached-matrix entry above, one level down: shape, dtype and length checks all
  pass, and the incomparability never surfaces. (`nl2sh-dense/dense_index.py`)
