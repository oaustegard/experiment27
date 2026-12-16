+++
id = "needle-tool-naming--shipped-model-usually-architecture-paper-plus-parts"
kind = "gotcha"
title = "A shipped model is usually its architecture paper plus the parts the paper concluded it needed"
source = "2026:needle-tool-naming"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2719"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A shipped model is usually its architecture paper plus the parts the paper
  concluded it needed.** Cactus Needle 2's model class is literally
  `SimpleAttentionNetwork`, but the 45,211,383-parameter checkpoint also carries
  `Engram` (hash-indexed n-gram lookup tables at two layers, 18.6% of
  parameters — the parametric store the paper concludes an attention-only stack
  lacks) and `HadamardMLP` (Walsh-Hadamard channel mixing, 3x512 diagonal
  parameters per block, nonlinear composition at near-zero parameter cost).
  Reading the paper as a description of the product overstates what was removed.
  (`needle-tool-naming/RESULTS.md`)
