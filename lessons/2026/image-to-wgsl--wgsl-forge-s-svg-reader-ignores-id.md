+++
id = "image-to-wgsl--wgsl-forge-s-svg-reader-ignores-id"
kind = "gotcha"
title = "wgsl-forge's SVG reader ignores id-scoped CSS classes (`#id .c0{fill:...}`)"
source = "2026:image-to-wgsl"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1159"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **wgsl-forge's SVG reader ignores id-scoped CSS classes (`#id .c0{fill:...}`).** The
  image-to-svg skill writes its colours that way, so every path compiled by wgsl-forge renders
  black. wgsl-forge itself is not fixed. Write the class declarations onto each path as attributes
  before compiling: `image-to-wgsl/svg_arm.py`, `inline_classes`.
