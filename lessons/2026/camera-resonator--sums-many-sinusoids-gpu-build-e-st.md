+++
id = "camera-resonator--sums-many-sinusoids-gpu-build-e-st"
kind = "gotcha"
title = "Sums of many sinusoids on the GPU: build e^{st} from float64 tables, never sin/exp in WGSL"
source = "2026:camera-resonator"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1198"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Sums of many sinusoids on the GPU: build e^{st} from float64 tables, never sin/exp in WGSL.** WGSL only
  promises `sin` to 2^-11 absolute (about −66 dB) inside [−π, π] and nothing outside it, so a sum of thousands
  of oscillators built on `sin` is guaranteed no better than that per partial (the guarantee, not a measurement). Precompute per mode
  `lo[t] = e^{s t}` for t < 64 and `hi[k] = e^{s·64k}` in float64 JS, store them as f32, and take
  `e^{s t} = hi[t >> 6] · lo[t & 63]`: one complex multiply, no transcendentals. Damped-mode sums matched float64 at
  −135.7 dB RMS on an iPhone and −141.5 dB on a Mac, with the state carried across blocks on the GPU.
  (`webgpu-bells/job.js`, `camera-resonator/web/engine.js`)
