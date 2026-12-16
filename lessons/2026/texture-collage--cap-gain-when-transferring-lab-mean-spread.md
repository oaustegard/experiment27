+++
id = "texture-collage--cap-gain-when-transferring-lab-mean-spread"
kind = "gotcha"
title = "Cap the gain when transferring Lab mean and spread onto a texture"
source = "2026:texture-collage"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2144"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Cap the gain when transferring Lab mean and spread onto a texture.** A tile with little chroma
  spread, scaled up to a region's spread, has its noise amplified and clipped out of gamut, and that
  shifts the region's mean. Gains capped at 4 (L) and 1.5 (a, b) cut the region-mean error from 1.43 to
  1.32 ΔE over 12 collages. (`texture-collage/RESULTS.md` finding 3)
