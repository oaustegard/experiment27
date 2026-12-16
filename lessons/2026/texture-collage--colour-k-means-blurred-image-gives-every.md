+++
id = "texture-collage--colour-k-means-blurred-image-gives-every"
kind = "gotcha"
title = "Colour k-means on a blurred image gives every edge a cluster of its own"
source = "2026:texture-collage"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2139"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Colour k-means on a blurred image gives every edge a cluster of its own.** The blend band between two
  flat colours is a colour of its own, and with K above the true count k-means spends a cluster on it: a
  two-colour test picture came out as three regions. Merging any component whose area is under 2.5
  times its boundary length, as well as the small ones, removes the bands.
  (`texture-collage/web/collage.js` `segment`)
