+++
id = "room-drum--simulation-stepped-at-audio-rate-webgpu-one"
kind = "gotcha"
title = "A simulation stepped at audio rate on WebGPU: one dispatch per step beats one workgroup that loops"
source = "2026:room-drum"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1212"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A simulation stepped at audio rate on WebGPU: one dispatch per step beats one workgroup that loops.**
  Keeping the whole grid in one workgroup's memory and running all 512 steps of a block in a single
  dispatch avoids the per-dispatch price, and it wins on small grids (1.1 vs 1.9 ms per 512 steps at 64x48 on
  a Mac's Apple GPU). But one workgroup runs on one GPU core, so above about 5k cells 512 separate dispatches
  are faster: 1.8 to 2.2 ms per block from 7k to 49k cells, 5.1 ms at 640x480, about 3.5 us a dispatch.
  Measure both before choosing; the cap on the single-workgroup kernel is `maxComputeWorkgroupStorageSize`
  (32 KB, 8,192 f32 cells, on the Mac; request it, the default is 16 KB). (`room-drum/RESULTS.md`)
