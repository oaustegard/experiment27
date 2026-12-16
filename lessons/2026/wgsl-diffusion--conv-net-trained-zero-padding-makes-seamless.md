+++
id = "wgsl-diffusion--conv-net-trained-zero-padding-makes-seamless"
kind = "gotcha"
title = "A conv net trained with zero padding makes seamless tiles when sampled with circular padding"
source = "2026:wgsl-diffusion"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2128"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A conv net trained with zero padding makes seamless tiles when sampled with circular padding.** No
  retraining: the wrap makes every edge pixel an interior pixel. Over 12 DTD texture classes the step across
  the tile edge was 1.00 times the step between neighbouring interior pixels, against 3.93 with zero padding,
  for a 20-step diffusion sample at twice the 64×64 training size. (`wgsl-diffusion/run/seam_check.py`)
