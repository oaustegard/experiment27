+++
id = "ettin-span256-remex--bias-free-final-layernorm-before-mean-pooling"
kind = "gotcha"
title = "A bias-free final LayerNorm before mean pooling removes one dimension"
source = "2026:ettin-span256-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1366"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A bias-free final LayerNorm before mean pooling removes one dimension.** Ettin-17m's pooled states have rank 255,
  not 256 (256th singular value 1e-08 of the first): the norm subtracts each token's mean and has no bias to put it
  back, and pooling is linear. Check the pooled spectrum before assuming hidden size equals rank. (`ettin-span256-remex/`)
