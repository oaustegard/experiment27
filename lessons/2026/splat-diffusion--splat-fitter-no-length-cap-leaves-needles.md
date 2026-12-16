+++
id = "splat-diffusion--splat-fitter-no-length-cap-leaves-needles"
kind = "gotcha"
title = "A splat fitter with no length cap leaves needles that a generative model learns"
source = "2026:splat-diffusion"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2124"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A splat fitter with no length cap leaves needles that a generative model learns.** 0.21% of
  1,024-splat fits had a long axis over a quarter of the tile, the diffusion model trained on them
  produced 0.37%, and they draw as straight lines across a texture. A post-hoc filter on long thin splats
  also removed woven textures' thread splats. Cap the length in the fitter. (`splat-diffusion/RESULTS.md`)
