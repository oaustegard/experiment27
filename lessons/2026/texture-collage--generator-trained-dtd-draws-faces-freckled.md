+++
id = "texture-collage--generator-trained-dtd-draws-faces-freckled"
kind = "gotcha"
title = "A generator trained on DTD draws faces for `freckled`"
source = "2026:texture-collage"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2135"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A generator trained on DTD draws faces for `freckled`.** `wgsl-diffusion` tiles of that class show
  skin and eyes (freckles are photographed on faces; the dataset itself was not checked), and a
  pattern matcher picks them for bright, smooth regions. Leave the class out of automatic choice.
  (`texture-collage/RESULTS.md` finding 8)
