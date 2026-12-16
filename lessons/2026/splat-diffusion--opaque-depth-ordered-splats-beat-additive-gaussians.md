+++
id = "splat-diffusion--opaque-depth-ordered-splats-beat-additive-gaussians"
kind = "gotcha"
title = "Opaque, depth-ordered splats beat additive Gaussians for generating textures, and stay an unordered set"
source = "2026:splat-diffusion"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2119"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Opaque, depth-ordered splats beat additive Gaussians for generating textures, and stay an unordered set.**
  Give each splat an opacity, an edge sharpness (footprint exp(-q^p/2), p = 1 + softplus(s)) and a depth,
  composite front to back by depth, and keep the depth as an ordinary feature: the denoiser still sees a set.
  Fits of 1,024 splats to DTD crops rose from 25.2 to 30.4 dB (median batch) with hard edges, and the generated
  textures stopped looking blurred. (`splat-diffusion/train/splats.py`, `web/splatdiff.js` `WGSL_SORT`)
