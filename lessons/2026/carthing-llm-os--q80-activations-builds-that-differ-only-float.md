+++
id = "carthing-llm-os--q80-activations-builds-that-differ-only-float"
kind = "gotcha"
title = "With Q8_0 activations, builds that differ only in float rounding can disagree by half a logit: separate bugs from that noise with an exact build, and measure your own floor"
source = "2026:carthing-llm-os"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2035"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **With Q8_0 activations, builds that differ only in float rounding can disagree by half a logit: separate bugs from
  that noise with an exact build, and measure your own floor.** Qwen3-0.6B Q4_0 in C, re-quantizing each matrix input to Q8_0 as llama.cpp
  does: two host builds differing only in `-ffp-contract=off` vs `fast` differed by up to 0.57 logits (RMS 0.08) over 28
  positions, because a 1-ulp change flips a Q8_0 rounding and the flip propagates through 28 layers. A NEON kernel (run in QEMU)
  against the scalar build came out at 0.30 over the scalar build's top-8 tokens, and a 0.05 tolerance failed it for no bug. The same C code with float activations and
  an f32 KV cache matched PyTorch on the same dequantized weights to 1.4e-4. So: compare an exact build against the reference
  to find bugs, then measure the quantized arithmetic's own floor and set the cross-build tolerance from it. Greedy text from
  two correct builds can still split at a near-tie. (`carthing-llm-os/tools/check_host.py`, `carthing-llm-os/results/host_check.json`)
