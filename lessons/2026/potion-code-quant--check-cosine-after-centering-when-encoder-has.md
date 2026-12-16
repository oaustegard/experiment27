+++
id = "potion-code-quant--check-cosine-after-centering-when-encoder-has"
kind = "gotcha"
title = "Check cosine after centering when the encoder has a shared mean"
source = "2026:potion-code-quant"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3319"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Check cosine after centering when the encoder has a shared mean.** SPECTER2
  vectors have raw pairwise cosine 0.85 among themselves; a fitted student at
  raw cosine 0.96 to the teacher is 0.71 centered, and the retrieval numbers
  track the centered figure. A raw cosine near 1 on such a model measures the
  mean, not the fit. (`potion-code-quant/check_centered.py`)
