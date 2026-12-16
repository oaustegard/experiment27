+++
id = "lowbit-scan-crossover--xr-needs-three-pip-installs-cold-ccotw"
kind = "gotcha"
title = "`xr` needs three pip installs on a cold CCotw container — it is not unavailable there"
source = "2026:lowbit-scan-crossover"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1624"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`xr` needs three pip installs on a cold CCotw container — it is not
  unavailable there.** `scripts/xr.py` imports `remex` to decompress the index
  and `onnxruntime` + `tokenizers` to encode the query, and a bare container has
  none of them, so the first call dies with `ModuleNotFoundError: remex` and the
  second with `ModuleNotFoundError: onnxruntime`. Both are one line:

  ```bash
  python3 -m pip install --break-system-packages remex onnxruntime tokenizers
  ```

  `remex` is on PyPI, published by the same author as the repo (verify via
  `pypi.org/pypi/remex/json` → `project_urls.Repository`) — do not assume a
  bare name on PyPI is the right package without checking. Total cost well
  under a minute; after that the resident server answers in **175 ms** warm, as
  documented. This is worth stating because the failure mode is not the missing
  package, it is concluding from an ImportError that a *mandated* check is
  structurally unavailable and writing that into the record — which happened in
  `lowbit-scan-crossover`, on the one check that would have prevented its
  rediscovery. See the duplication map.
