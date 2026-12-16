+++
id = "carthing-llm-os--reproduce-ggml-s-quantizers-byte-byte-c"
kind = "gotcha"
title = "To reproduce ggml's quantizers byte for byte in C, turn off FMA contraction"
source = "2026:carthing-llm-os"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2047"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **To reproduce ggml's quantizers byte for byte in C, turn off FMA contraction.** clang on AArch64 fuses
  `x*id + 8.5f` (`id` is the inverse block scale) in `quantize_row_q4_0_ref` into one fused multiply-add by
  default, and gcc does the same in its default GNU mode; the single rounding
  moved one value across the truncation and changed 1 Q4_0 block in 32,000 against gguf-py. `#pragma clang fp
  contract(off)` in the quantizer (or `-ffp-contract=off`) makes them identical. Dot products need no such care: a
  tolerance check is the right test there. (`carthing-llm-os/src/q4.c`)
