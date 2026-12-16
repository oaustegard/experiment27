+++
id = "ettin-wgsl-train--two-seeds-small-data-arm-are-not"
kind = "gotcha"
title = "Two seeds of a small-data arm are not a baseline"
source = "2026:ettin-wgsl-train"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:926"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Two seeds of a small-data arm are not a baseline.** adapter-library's published warm-start arms at 64 labels (0.746, 0.750) did not reproduce once the library adapters were rebuilt: 0.608 and 0.680, mean 0.703 over 10 seeds. A two-seed gap of 0.055 reversed to +0.024 the other way. (`ettin-wgsl-train/RESULTS.md` finding 5)
