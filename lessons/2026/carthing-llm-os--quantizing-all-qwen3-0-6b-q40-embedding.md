+++
id = "carthing-llm-os--quantizing-all-qwen3-0-6b-q40-embedding"
kind = "gotcha"
title = "Quantizing all of Qwen3-0.6B to Q4_0, embedding and tied output table included, leaves 71% top-1 agreement with bf16"
source = "2026:carthing-llm-os"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2043"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Quantizing all of Qwen3-0.6B to Q4_0, embedding and tied output table included, leaves 71% top-1 agreement with bf16.**
  Measured on a 115-token paragraph (`EVAL_TEXT` in `convert.py`), PyTorch with float activations on both sides, gguf-py's
  Q4_0 on every matrix (the choice `llama-quantize --pure` makes); a short factual prompt gave
  the same 16 greedy tokens. At 0.6B the tied embedding is a quarter of the weights. (`carthing-llm-os/results/convert.json`)
