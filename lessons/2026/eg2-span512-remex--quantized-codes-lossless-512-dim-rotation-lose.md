+++
id = "eg2-span512-remex--quantized-codes-lossless-512-dim-rotation-lose"
kind = "gotcha"
title = "Quantized codes of a lossless 512-dim rotation lose recall at the same bit width and gain it at the same bytes"
source = "2026:eg2-span512-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1326"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Quantized codes of a lossless 512-dim rotation lose recall at the same bit width and gain it at the same bytes.** EG2's 512 rotated
  coordinates reproduce 768-dim fp32 search exactly, yet 2-bit remex codes on them lose 0.03 recall@10 against 2-bit
  codes at 768 (Bluesky index, 61,674 posts), probably because 768 codes of a rank-512 signal carry 50% more bits.
  Spending the saved bytes on bit width pays: 3 bits × 512 (192 B) beats 2 bits × 768 (192 B) by
  +0.056. Rotation beats the Matryoshka prefix at every width. For a quantized ONNX model the basis comes from the
  dequantized projection weight (MatMulNBits, low nibble first), so no data is needed. (`eg2-span512-remex/`)
