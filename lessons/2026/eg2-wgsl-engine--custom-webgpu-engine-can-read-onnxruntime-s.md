+++
id = "eg2-wgsl-engine--custom-webgpu-engine-can-read-onnxruntime-s"
kind = "gotcha"
title = "A custom WebGPU engine can read onnxruntime's external-data file directly"
source = "2026:eg2-wgsl-engine"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1290"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A custom WebGPU engine can read onnxruntime's external-data file directly.** Walk the ONNX
  graph once in Python, name each initializer by role, and write its byte offset and length in
  `*.onnx_data` to a JSON manifest. Upload the whole data file as one storage buffer and pass word
  offsets in uniforms. The engine and an onnxruntime-web fallback then share one download and one
  HTTP cache entry, and the ORT JS and wasm (~10 MB+) load only if the engine fails.
  (`eg2-wgsl-engine/run/manifest.py`)
