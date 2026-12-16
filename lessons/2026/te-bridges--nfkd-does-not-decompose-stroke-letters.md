+++
id = "te-bridges--nfkd-does-not-decompose-stroke-letters"
kind = "gotcha"
title = "NFKD does not decompose stroke letters"
source = "2026:te-bridges"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1749"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **NFKD does not decompose stroke letters** (ł, ø, đ, þ, ß, œ). `normalize("NFKD")
  .encode("ascii","ignore")` turns "Odrzywołek" into "Odrzywoek" and breaks
  author-name matching. Use the pre-translation table in
  `te-bridges/scripts/te_common.py::ascii_fold`.
