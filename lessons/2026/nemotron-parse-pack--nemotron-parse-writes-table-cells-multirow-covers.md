+++
id = "nemotron-parse-pack--nemotron-parse-writes-table-cells-multirow-covers"
kind = "gotcha"
title = "Nemotron Parse writes `{}` in table cells a `\\multirow` covers, and NVIDIA's `latex2html` keeps them as cells"
source = "2026:nemotron-parse-pack"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2066"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Nemotron Parse writes `{}` in table cells a `\multirow` covers, and NVIDIA's `latex2html` keeps them as cells.**
  Every row under a merged cell shifts right by one; read `{}` as empty before converting.
  (`nemotron-parse-pack/run/np_pages.py`)
