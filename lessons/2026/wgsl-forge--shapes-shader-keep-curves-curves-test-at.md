+++
id = "wgsl-forge--shapes-shader-keep-curves-curves-test-at"
kind = "gotcha"
title = "Shapes in a shader: keep curves as curves, and test at more than one size"
source = "2026:wgsl-forge"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1127"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Shapes in a shader: keep curves as curves, and test at more than one size.** Flattening SVG
  curves to line segments at the SVG's own size looked fine at that size, but at 512 px left 1.8%
  less ink, an error that never shrinks with resolution. Exact distance to quadratic Béziers
  (cubics split into a few quadratics, error n⁻³) made the error pure antialiasing, falling from
  4.58 to 0.38 levels between 48 and 768 px. Measure the ink ratio against a reference renderer at
  two sizes. (`wgsl-forge/RESULTS.md` finding 6, `tests/scale_check.py`)
