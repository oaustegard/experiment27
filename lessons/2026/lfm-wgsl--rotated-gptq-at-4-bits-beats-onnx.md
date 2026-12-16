+++
id = "lfm-wgsl--rotated-gptq-at-4-bits-beats-onnx"
kind = "gotcha"
title = "Rotated GPTQ at 4 bits beats onnx-community's q4 export at fewer bytes, and 2 bits break a 1.7B chat model"
source = "2026:lfm-wgsl"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2333"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Rotated GPTQ at 4 bits beats onnx-community's q4 export at fewer bytes, and 2 bits break a 1.7B chat
  model.** LFM3-1.7B, scored against bf16: GPTQ in a 256-wide randomized-Hadamard basis onto Lloyd-Max
  levels with an fp16 scale per 32 (993 MB) has text KL 0.043 and top-1 0.872. onnx-community's
  MatMulNBits q4 (1107 MB) has 0.101 and 0.824. At 3 bits the replies stay fluent but get facts wrong.
  At 2 bits, rotated GPTQ keeps 0.63 top-1 but emits stray `</think>` tags and repeats itself, and
  round-to-nearest collapses (perplexity 3525). Check generations, not only KL: 3-bit KL looked close
  to q4 on text. Also note that onnx-community LFM3 exports set `accuracy_level` 4 (int8 activations;
  cosine 0.9975 to exact) and permute q/k head dims to onnxruntime's partial-RoPE pairing.
  (`lfm-wgsl/README.md` LFM3 section, `lfm-wgsl/run/quant3.py`)
