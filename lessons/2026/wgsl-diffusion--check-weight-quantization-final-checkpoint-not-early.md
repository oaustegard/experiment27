+++
id = "wgsl-diffusion--check-weight-quantization-final-checkpoint-not-early"
kind = "gotcha"
title = "Check weight quantization on the final checkpoint, not an early one"
source = "2026:wgsl-diffusion"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2132"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Check weight quantization on the final checkpoint, not an early one.** Symmetric int8 per output row
  cost a diffusion U-Net 42.3 dB PSNR (against f32 sampling) at 15k steps and 34.4 dB at 60k (the
  cause was not measured). f16 activations stayed at about 84 dB at both. (`wgsl-diffusion/run/quant_sim.py`)
