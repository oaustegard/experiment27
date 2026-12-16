+++
id = "kokoro-web--onnxruntime-folds-fp16-cast-weights-back-fp32"
kind = "gotcha"
title = "onnxruntime folds fp16 + `Cast` weights back to fp32 at load but keeps `DequantizeLinear` int8 weights packed"
source = "2026:kokoro-web"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:769"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **onnxruntime folds fp16 + `Cast` weights back to fp32 at load but keeps `DequantizeLinear` int8 weights packed.**
  An fp16 Kokoro file used as much memory as fp32 (1.33 vs 1.30 GB in the browser); int8 files used 750–800 MB, at the
  same speed. fp16 saves download only. (`kokoro-web` Finding 6)
