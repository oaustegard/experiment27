+++
id = "monad-weight-edit--ort-web-webgpu-numbers-from-swiftshader-are"
kind = "negative"
title = "ORT-web WebGPU numbers from SwiftShader are not the GPU's (monad-weight-edit)"
source = "2026:monad-weight-edit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4882"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### ORT-web WebGPU numbers from SwiftShader are not the GPU's (monad-weight-edit)

The same onnxruntime-web 1.30 WebGPU graph gave logits up to 2.7 off the CPU reference on SwiftShader in headless Chromium and
5.5e-5 off on a real Mac GPU; its WASM backend in the same SwiftShader browser matched to 3.6e-5. A large SwiftShader
difference that still picks the same greedy token is not a bug in the graph. Check on a real GPU before chasing it (the GPU
Bridge, `gpu-bridge/`, runs jobs on Oskar's devices).
