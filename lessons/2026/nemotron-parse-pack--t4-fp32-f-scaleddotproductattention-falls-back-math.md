+++
id = "nemotron-parse-pack--t4-fp32-f-scaleddotproductattention-falls-back-math"
kind = "gotcha"
title = "On a T4 in fp32, `F.scaled_dot_product_attention` falls back to the math kernel and builds the whole score matrix"
source = "2026:nemotron-parse-pack"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2063"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **On a T4 in fp32, `F.scaled_dot_product_attention` falls back to the math kernel and builds the whole score
  matrix.** 13k ViT tokens asked for 10.6 GB and OOMed; splitting queries into chunks of 2048 gives the same
  attention in about 1.7 GB. (`nemotron-parse-pack/run/kaggle_eval.py` `_chunked`)
