+++
id = "docling-v2-pack--porting-vlm-wgsl"
kind = "method"
title = "Porting a VLM to WGSL (docling-v2-pack)"
source = "2026:docling-v2-pack"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6394"
section = "Not done"
tags = []
supersedes = []
+++
### Porting a VLM to WGSL (docling-v2-pack)

- **Prove the engine against fake quantization, not against the float model.** A packed engine's output diverging from
  bf16 can be the pack or a kernel bug. Running PyTorch with the pack's exact arithmetic (codes times an fp16 scale,
  `docling-v2-pack/run/quant.py`) gave the same 24 tokens as the engine for each pack, which separates the two; against
  bf16 alone the same pack looked broken on the test crop. (`docling-v2-pack` Finding 1)
- **Greedy similarity to the float model is a coarse packing signal.** One changed early token makes a page drift, so
  per-page similarity is bimodal and int8 itself scored 0.70 on some pages. Thirty pages separated a 4-bit table with 7-bit matrices, and 6-bit matrices,
  from int8 (95% intervals below zero) but not 7-bit from 8-bit; a ground-truth benchmark is needed below that.
  (`docling-v2-pack` Findings 2-4)
- **A task name in a prompt may not be a special token.** Granite Docling's `<detailed>` is plain text whose BPE merges
  depend on its neighbours, so a page without a BPE encoder must carry precomputed ids per prompt rather than splice
  special-token ids. Check `tokenizer(prompt)` for every task tag before assuming. (`docling-v2-pack` engine notes)
- **transformers' image processor output depends on whether torchvision is installed.** The torchvision backend and the
  PIL backend differ by 1-2 grey levels on 0.01-0.3% of pixels for Granite Docling; a JS port of PIL's bicubic matches
  the PIL backend exactly. Name the backend a parity fixture came from. (`docling-v2-pack` Finding 6)
