+++
id = "ettin-span256-remex--narrower-int8-layer-needs-wider-code-range"
kind = "gotcha"
title = "A narrower int8 layer needs a wider code range, and int8 variants are judged against the fp32 layer"
source = "2026:ettin-span256-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1361"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A narrower int8 layer needs a wider code range, and int8 variants are judged against the fp32 layer.** Against the
  fp32 checkpoint head, Ettin's shipped 768-wide head (int8, ±63) agrees on 0.989 of the top 10. A folded 256-wide
  head agrees on 0.985 at ±63 and 0.992 at ±127: it has a third of the columns to average rounding noise over.
  Compared against the shipped model instead, every new rounding is also charged for the rounding the package already
  carries, which first made a second rounding look like the cause. (`ettin-span256-remex/run/fold.py`)
