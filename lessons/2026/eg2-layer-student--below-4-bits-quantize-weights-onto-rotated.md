+++
id = "eg2-layer-student--below-4-bits-quantize-weights-onto-rotated"
kind = "gotcha"
title = "Below 4 bits, quantize weights onto a rotated Gaussian codebook with GPTQ, not a uniform grid"
source = "2026:eg2-layer-student"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2325"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Below 4 bits, quantize weights onto a rotated Gaussian codebook with GPTQ, not a uniform
  grid.** Full EG2's 24 layers (32K vocabulary): at 3 bits, round-to-nearest keeps 0.642 top-10
  agreement, GPTQ 0.742, a randomized-Hadamard rotation plus Lloyd-Max levels with fp16 block
  scales 0.690 at 10 MB less, and GPTQ rounding onto that rotated grid 0.780 (75 MB, hit@10
  −0.004). At 2 bits: 0.041, 0.390, 0.176 and 0.591. The remex/HIGGS vector-quantization
  result (codebook shape matters most at 2–3 bits) carries to weights, and calibration adds
  more on top. fp32 block scales cost a full bit per weight at block 32; use fp16.
  (`eg2-layer-student/run/quant_full.py`, RESULTS Round 5)
