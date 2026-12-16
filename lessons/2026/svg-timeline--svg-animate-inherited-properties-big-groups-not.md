+++
id = "svg-timeline--svg-animate-inherited-properties-big-groups-not"
kind = "gotcha"
title = "In SVG, animate inherited properties on big groups, not `opacity` or `transform`"
source = "2026:svg-timeline"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1924"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **In SVG, animate inherited properties on big groups, not `opacity` or
  `transform`.** Chromium composites a group with a running `opacity` or
  `transform` animation as its own layer on every frame, even while the value
  holds at 1 / `none`. 59 full-canvas paint groups held that way played a
  traced image at 9 fps headless; with no animation on them, 50–57. Animating
  `fill-opacity`, `stroke-opacity` and `stroke-width` (inherited, no layer)
  gave 19–60 across the loop. On a few *small* groups the reverse holds:
  six twinkling glow groups ran at 56 fps on `opacity` and 12 on
  custom-property `calc()` fill-opacity. Blur filters were the other cost;
  radial-gradient circles replace them. Measure both ways. (`svg-timeline/`)
