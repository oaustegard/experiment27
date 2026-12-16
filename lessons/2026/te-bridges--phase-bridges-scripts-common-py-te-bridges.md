+++
id = "te-bridges--phase-bridges-scripts-common-py-te-bridges"
kind = "method"
title = "- `phase-a-bridges/scripts/common.py` ↔ `te-bridges/scripts/te_common.py` — were near-identical."
source = "2026:te-bridges"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5042"
section = "Duplication map"
tags = []
supersedes = []
+++
- `phase-a-bridges/scripts/common.py` ↔ `te-bridges/scripts/te_common.py` —
  were near-identical. Generic parts now extracted to `_lib/pipeline.py` and
  `_lib/textnorm.py`; both files re-export so call sites are unchanged.
