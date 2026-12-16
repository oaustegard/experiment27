+++
id = "bekko-embedding-bench--run-power-analysis-before-compute-budget-not"
kind = "gotcha"
title = "Run the power analysis before the compute budget, not after"
source = "2026:bekko-embedding-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4201"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Run the power analysis before the compute budget, not after.** 67 of 78
  minutes of encoding went to a 2x2 of axes (encoder size, chunking strategy)
  whose measured effects all landed inside the noise of a 6-instance benchmark.
  Sizing the corpus for rigour was right; replicating it across axes the sample
  could not resolve was not. Ask "what effect size can n detect?" first, then buy
  only the cells that clear it. (`bekko-embedding-bench`)
