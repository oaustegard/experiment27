+++
id = "token-pooling-remex--late-interaction-colbert-style-head-quantizing-tokens"
kind = "gotcha"
title = "On a late-interaction (ColBERT-style) head, quantizing tokens beats pooling tokens per byte saved"
source = "2026:token-pooling-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3148"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **On a late-interaction (ColBERT-style) head, quantizing tokens beats pooling
  tokens per byte saved.** NeoMME 128-d tokens, SciFact: `HierarchicalTokenPooling`
  factor 2 (2x smaller) costs −0.019 [−0.029, −0.009] nDCG@10 and factor 4
  −0.026; remex 2-bit (16x smaller) costs −0.013 [−0.025, −0.002] and remex
  1-bit (32x) −0.013 [−0.028, +0.002]. Pooling's remaining case is compute:
  MaxSim FLOPs scale with token count, and a decode-then-dot codec does not
  change them. (`neomme-remex-quant/RESULTS.md`) **Qualified by `token-pooling-remex`:** this
  holds because NeoMME's 1-bit codec was nearly free; see the entry on the
  2-bit-to-1-bit drop below.
