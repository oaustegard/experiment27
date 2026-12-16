+++
id = "embeddinggemma2-webgpu-tail--headless-chromium-webgpu-needs-http-127-0"
kind = "gotcha"
title = "Headless Chromium WebGPU needs an `http://127.0.0.1` page"
source = "2026:embeddinggemma2-webgpu-tail"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1049"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Headless Chromium WebGPU needs an `http://127.0.0.1` page.** `about:blank` and `file://` have no
  `navigator.gpu`; serve the directory with `python3 -m http.server` and launch Chromium with
  `--enable-unsafe-webgpu --use-angle=swiftshader --use-webgpu-adapter=swiftshader
  --enable-features=Vulkan`. SwiftShader is a software rasterizer: correct, and 10-1000x off real-GPU
  timings. (`embeddinggemma2-webgpu-tail/run/run_gpu.py`)
