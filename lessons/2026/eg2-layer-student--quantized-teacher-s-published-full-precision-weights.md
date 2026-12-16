+++
id = "eg2-layer-student--quantized-teacher-s-published-full-precision-weights"
kind = "gotcha"
title = "A quantized teacher's published full-precision weights are a different teacher"
source = "2026:eg2-layer-student"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2318"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A quantized teacher's published full-precision weights are a different teacher.**
  EmbeddingGemma 2's bf16 release agrees with its own q4 ONNX on only 0.87 of the top 10
  (cosine 0.990). When targets or an index came from the q4 file, initialise any student
  or reference from that file's weights, dequantized: MatMulNBits is 4-bit, block 32,
  low nibble first; fused qkv and gate/up split by the per-layer head sizes; and the
  GatherBlockQuantized token table has the sqrt(hidden) embedding scale folded in.
  `eg2-layer-student/run/model.py` `q4_weights()`. (`eg2-layer-student/ERRORS.md` 1, 2)
