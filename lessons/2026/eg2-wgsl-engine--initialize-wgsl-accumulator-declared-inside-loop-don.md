+++
id = "eg2-wgsl-engine--initialize-wgsl-accumulator-declared-inside-loop-don"
kind = "gotcha"
title = "Initialize a WGSL accumulator declared inside a loop; don't rely on the zero default"
source = "2026:eg2-wgsl-engine"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1283"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Initialize a WGSL accumulator declared inside a loop; don't rely on the zero default.** A
  `var part: array<f32, 8>;` in a loop body kept its previous iteration's values on Chromium's
  Tint/SwiftShader, so a blockwise q4 matmul summed each block into the next and the 4-layer EG2
  cut came out at cosine 0.94 to onnxruntime instead of 1.0. `var part = array<f32, 8>(0.0, ...)`
  fixed it. Found by bisecting: run the first n dispatches, copy one activation buffer back and compare
  it with a NumPy forward pass step by step (`Eg2Engine.probe`). Give activation buffers `COPY_SRC`,
  or the probe's copy fails validation silently and every buffer reads as zeros. (`eg2-wgsl-engine/web/engine.js`)
