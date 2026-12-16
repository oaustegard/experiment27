+++
id = "image-to-wgsl--gpu-bridge-jobs-guard-each-frame-keep"
kind = "gotcha"
title = "GPU bridge jobs: guard each frame and keep the timeout to minutes"
source = "2026:image-to-wgsl"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1173"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **GPU bridge jobs: guard each frame and keep the timeout to minutes.** The GPU bridge
  (`docs/gpu-bridge.md` in claude-workspace) runs a WebGPU job on Oskar's phone or laptop and
  commits the result. A job that hits its timeout returns nothing, including the work it had
  finished, while lines logged through the job's `ctx.log` survive a job that throws. One shader
  that ran for minutes per frame lost a whole job this way. `image-to-wgsl/bridge/job.js` stops
  timing a shader after one frame over 2 s (an arbitrary bound) and records that frame.
