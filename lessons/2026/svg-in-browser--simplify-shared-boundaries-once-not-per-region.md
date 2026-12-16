+++
id = "svg-in-browser--simplify-shared-boundaries-once-not-per-region"
kind = "gotcha"
title = "Simplify shared boundaries once, not per region, or vectorized images tear"
source = "2026:svg-in-browser"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1934"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Simplify shared boundaries once, not per region, or vectorized images tear.**
  Douglas–Peucker run on each region's outline separately moves the two sides of a
  shared edge differently, and the background shows through the slivers between
  them (0.8–2% of pixels on a photo; a stroke=fill cover hides only part of it). Cut
  every outline at junctions (vertices where 3+ regions meet, or diagonal saddles;
  both are decided by the vertex's four pixels, so both sides agree), simplify each
  arc once through a cache keyed by its first edge, and give the neighbor the
  reversed points: 0.000% uncovered even with no stroke, and a smaller file. Same
  idea as TopoJSON / mapshaper arcs. (`svg-in-browser/`)
