+++
id = "embed-lora-creator--check-learning-rate-second-data-set-before"
kind = "gotcha"
title = "Check a learning rate on a second data set before adopting it"
source = "2026:embed-lora-creator"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2194"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Check a learning rate on a second data set before adopting it.** Raising a rank-2 embedder LoRA's rate
  from 5e-4 to 2e-3 lifted SciFact nDCG@10 from 0.585 to 0.636 when training on the set's own queries
  (three seeds, output matrix frozen). The same change took NFCorpus from 0.249 to 0.205, below the 0.256 of
  the model with no adapter. (`embed-lora-creator/RESULTS.md` findings 4 and 5)
