+++
id = "ettin-wgsl-train--swiftshader-webgpu-job-takes-all-4-cpus"
kind = "gotcha"
title = "A SwiftShader WebGPU job takes all 4 CPUs, so anything timed beside it is wrong"
source = "2026:ettin-wgsl-train"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:928"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A SwiftShader WebGPU job takes all 4 CPUs, so anything timed beside it is wrong.** A PyTorch training run sped from about 530 s per 100 steps to 25 s per 100 steps when a headless-Chromium SwiftShader job beside it was stopped. Time CPU baselines with nothing else running, or take the time from an earlier uncontended run. (`ettin-wgsl-train/RESULTS.md` log)
