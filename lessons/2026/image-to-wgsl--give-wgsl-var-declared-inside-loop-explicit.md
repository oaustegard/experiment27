+++
id = "image-to-wgsl--give-wgsl-var-declared-inside-loop-explicit"
kind = "gotcha"
title = "Give a WGSL `var` declared inside a loop an explicit initialiser"
source = "2026:image-to-wgsl"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1138"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Give a WGSL `var` declared inside a loop an explicit initialiser.** The spec zero-initialises
  it on every iteration. On SwiftShader an array declared as `var out: array<f32, 10>;` inside a
  loop kept the previous iteration's values. The splat trainer's gradients then correlated only
  0.7 with PyTorch's. Writing `= array<f32, 10>(0., ...)` fixed it, and the gradient check passed to
  under 1e-3 relative error. Other implementations were not tested for this.
  (`image-to-wgsl/web/gputrain.js`, backward pass)
