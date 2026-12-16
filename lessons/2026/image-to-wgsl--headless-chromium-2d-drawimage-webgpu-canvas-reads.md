+++
id = "image-to-wgsl--headless-chromium-2d-drawimage-webgpu-canvas-reads"
kind = "gotcha"
title = "In headless Chromium a 2D `drawImage` of a WebGPU canvas reads back zeros, though a screenshot shows the frame"
source = "2026:image-to-wgsl"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1155"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **In headless Chromium a 2D `drawImage` of a WebGPU canvas reads back zeros, though a
  screenshot shows the frame.** This was with the flags in the entries above. To check pixels,
  render to an offscreen `rgba8unorm` texture and copy it out, as `wgsl-forge/harness/gpu.mjs` does.
  (`image-to-wgsl/RESULTS.md` log)
