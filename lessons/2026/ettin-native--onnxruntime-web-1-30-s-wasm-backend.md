+++
id = "ettin-native--onnxruntime-web-1-30-s-wasm-backend"
kind = "gotcha"
title = "onnxruntime-web 1.30's wasm backend has no GatherBlockQuantized kernel; unpack the table with standard ops instead"
source = "2026:ettin-native"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1251"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **onnxruntime-web 1.30's wasm backend has no GatherBlockQuantized kernel; unpack the table
  with standard ops instead.** A q4 graph whose token table is GatherBlockQuantized (EG2's own
  q4, or `MatMulNBitsQuantizer` with Gather quantized) fails at session creation on wasm and
  runs on WebGPU. Replacing that one node by Gather of the packed uint8 rows, zero points and
  scales, BitwiseAnd/BitShift, Cast, Sub and Mul keeps the bytes and the vectors (cos ≥
  0.9999998) and runs on both; MatMulNBits itself has a wasm kernel.
  `eg2-layer-student/run/export.py` `unpack_gather()`, checked by `run/smoke_web.py --file
  model_q4w.onnx`. (`ettin-native/run/export.py` builds int4/int8 tables the same way.)
