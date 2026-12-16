+++
id = "texture-collage--keep-region-edges-smooth-when-coarse-label"
kind = "gotcha"
title = "To keep region edges smooth when a coarse label map is zoomed, store each cell's distance to its region's edge as well as its label"
source = "2026:texture-collage"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2148"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **To keep region edges smooth when a coarse label map is zoomed, store each cell's distance to its
  region's edge as well as its label.** Rebuild by interpolating, for each label among the 4 nearest
  cells, +distance where the cell has that label and −distance where it does not, and take the largest.
  At 192 cells on a 768 px picture this mislabelled 0.72% of pixels against 3.50% for nearest labels,
  3.07% for bilinear label weights and 2.81% for a 3×3 B-spline, and it traces diagonals straight
  where the others keep the map's stairs; 96 cells with distances matched 192 without. Use square cells: a
  map whose rows were H / round(H / cell) apart drifted from a shader assuming square cells and made 256
  cells worse than 192. (`texture-collage/splat/splatcollage.js` `labelMap`, `RESULTS.md` round 3)
