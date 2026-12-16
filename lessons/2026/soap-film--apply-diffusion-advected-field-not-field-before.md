+++
id = "soap-film--apply-diffusion-advected-field-not-field-before"
kind = "gotcha"
title = "Apply diffusion to the advected field, not to the field before advection"
source = "2026:soap-film"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2090"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Apply diffusion to the advected field, not to the field before advection.** With k = D·dt/dx², `moved + k·∇²(old)` can exceed
  the largest value anywhere when the flow is fast, because the Laplacian comes from the arrival cell and the
  value from the departure cell. `moved + k·∇²(moved)` with 4k < 1 is an average and cannot, provided the advection lookup is itself clamped. Check it as a
  maximum principle: with sources off, min and max must stay inside their starting range. (`soap-film/run/check.mjs`, 5b)
