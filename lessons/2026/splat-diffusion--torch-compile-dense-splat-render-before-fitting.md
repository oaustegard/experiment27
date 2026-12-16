+++
id = "splat-diffusion--torch-compile-dense-splat-render-before-fitting"
kind = "gotcha"
title = "`torch.compile` a dense splat render before fitting thousands of images"
source = "2026:splat-diffusion"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2115"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **`torch.compile` a dense splat render before fitting thousands of images.** Rendering B × K × P
  Gaussians in eager PyTorch is a chain of memory-bound elementwise ops; compiled, one batch of 32
  crops × 1,024 splats × 1,000 steps went from 61 s to 6.1 s on an A100. Check compiled against eager
  on CPU first (they agreed to 0.0). (`splat-diffusion/train/splats.py`, `render_pix`)
