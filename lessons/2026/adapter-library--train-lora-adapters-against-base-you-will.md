+++
id = "adapter-library--train-lora-adapters-against-base-you-will"
kind = "gotcha"
title = "Train LoRA adapters against the base you will ship, quantized"
source = "2026:adapter-library"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2180"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Train LoRA adapters against the base you will ship, quantized.** Round 1's rank-8 spikes, trained
  on fp32 Ettin-17m, lost 0.029 on average when the base was packed to int8 matmuls and a 4-bit token
  table. A fully fine-tuned model lost 0.0075 to the same packing (browser-decider). The fp16 adapter
  itself cost nothing: on an fp32 base it matched PyTorch (0.704 vs 0.704). Fake-quantize the frozen base
  before LoRA training, as QLoRA does. (`adapter-library/RESULTS.md`, system v0.1.0)
