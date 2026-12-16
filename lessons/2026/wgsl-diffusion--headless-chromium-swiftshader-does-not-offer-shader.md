+++
id = "wgsl-diffusion--headless-chromium-swiftshader-does-not-offer-shader"
kind = "gotcha"
title = "Headless Chromium on SwiftShader does not offer `shader-f16`, so store f16 as pairs packed into u32"
source = "2026:wgsl-diffusion"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:915"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Headless Chromium on SwiftShader does not offer `shader-f16`, so store f16 as pairs packed into u32.**
  `pack2x16float` / `unpack2x16float` are core WGSL and work on every adapter. Make each thread write two
  adjacent elements (keep widths even) so no two threads share a word. In `wgsl-diffusion` it halved activation
  memory (512² guided: 1147 → 574 MB), cost 3-7% time on an Apple GPU, and matched f32 storage at 86.7 dB PSNR
  on a 20-step diffusion sample. Keep the sampler state in f32. (`wgsl-diffusion/web/diffusion.js`, `LDFN`, `ST2`)
