+++
id = "wgsl-image-diffusion--smooth-reserved-word-wgsl"
kind = "gotcha"
title = "`smooth` is a reserved word in WGSL"
source = "2026:wgsl-image-diffusion"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2112"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **`smooth` is a reserved word in WGSL**; a uniform struct field named `smooth` fails shader creation.
  (`wgsl-image-diffusion/web/diffusion.js`)
