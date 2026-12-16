+++
id = "neomme-remex-quant--quantize-wide-rather-than-truncate-narrow-does"
kind = "gotcha"
title = "\"Quantize wide rather than truncate narrow\" does not hold on an encoder trained at the truncation dims — measure the dim×bits grid per model"
source = "2026:neomme-remex-quant"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3137"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **"Quantize wide rather than truncate narrow" does not hold on an encoder
  trained at the truncation dims — measure the dim×bits grid per model.** On
  NeoMME-260M's dense head (Matryoshka-trained at 128/256/512/1024), fp32
  1024→256 costs 0.015 nDCG@10 on SciFact while 4→2→1 bits at 1024-d costs
  0.020 then 0.025 more. remex 4-bit at a truncated dim wins every byte budget
  from 64 B to 512 B: at 128 B, 4-bit d=256 beats 1-bit d=1024 by +0.024
  [+0.001, +0.048] and beats ST binary by +0.025 [+0.005, +0.045]; at 512 B,
  4-bit d=1024 matches fp32 (−0.002 [−0.012, +0.008]) and beats fp32 d=128 by
  +0.036. The entry above compared bits against fp32 truncation on encoders
  where truncation was expensive; the bits-below-4-are-expensive half holds on
  both, the truncation half is the encoder's. (`neomme-remex-quant/RESULTS.md`)
