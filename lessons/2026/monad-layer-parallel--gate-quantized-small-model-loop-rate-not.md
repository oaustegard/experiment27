+++
id = "monad-layer-parallel--gate-quantized-small-model-loop-rate-not"
kind = "negative"
title = "Gate a quantized small model on loop rate, not KL (monad-layer-parallel)"
source = "2026:monad-layer-parallel"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4853"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### Gate a quantized small model on loop rate, not KL (monad-layer-parallel)

A next-token KL screen does not predict what quantization does to free generation. On the loop-edited Monad (56.7M),
int4 round-to-nearest screened at KL 0.13 and tripled the greedy loop rate on the test set (5.8% to 18.6%), undoing most of
the loop edit; int4 plus 16 folded layer pairs passed a KL gate of 0.35 at 0.25 and collapsed to 42% loops. int8 (KL 0.003)
matched fp32 exactly. GPTQ and HQQ did not repair the int4 error (0.27, 0.14). For a small model whose failure mode is
repetition, screen with a short generation run and count loops before trusting any KL threshold.
`monad-layer-parallel/RESULTS.md`.
