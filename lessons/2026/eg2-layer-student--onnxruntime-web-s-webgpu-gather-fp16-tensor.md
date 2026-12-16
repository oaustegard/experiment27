+++
id = "eg2-layer-student--onnxruntime-web-s-webgpu-gather-fp16-tensor"
kind = "gotcha"
title = "onnxruntime-web's WebGPU Gather on an fp16 tensor needs `shader-f16`"
source = "2026:eg2-layer-student"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1259"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **onnxruntime-web's WebGPU Gather on an fp16 tensor needs `shader-f16`.** Gathering fp16
  scales failed on SwiftShader WebGPU ("Program Gather requires f16 but the device does not
  support it") while wasm ran the same file. Cast an fp16 initializer to fp32 *before* the
  Gather: ORT folds the Cast at load, the stored bytes stay fp16, and no f16 kernel runs.
  (`eg2-layer-student/run/export.py` `table_nbit()`, ERRORS 10)
