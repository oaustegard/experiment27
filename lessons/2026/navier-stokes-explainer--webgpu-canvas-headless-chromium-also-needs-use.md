+++
id = "navier-stokes-explainer--webgpu-canvas-headless-chromium-also-needs-use"
kind = "gotcha"
title = "A WebGPU canvas in headless Chromium also needs `--use-vulkan=swiftshader`"
source = "2026:navier-stokes-explainer"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1054"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A WebGPU canvas in headless Chromium also needs `--use-vulkan=swiftshader`.** With only the
  compute-oriented flags above, compute and buffer readback work, but the first frame that presents
  to a canvas loses the device ("A valid external Instance reference no longer exists") and every
  later submit is a silent no-op: frames keep counting and every readback returns zero. Adding
  `--use-vulkan=swiftshader` fixes it; `WebGPUService`, `--headless=new` and
  `--enable-unsafe-swiftshader` do not. Listen on `device.lost`, or a dead device reads as a page
  that renders nothing. (`navier-stokes-explainer/run/verify.mjs`)
