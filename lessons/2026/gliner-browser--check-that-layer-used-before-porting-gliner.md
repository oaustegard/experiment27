+++
id = "gliner-browser--check-that-layer-used-before-porting-gliner"
kind = "gotcha"
title = "Check that a layer is used before porting it: `gliner`'s bi-encoder builds a BiLSTM it never calls"
source = "2026:gliner-browser"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2078"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Check that a layer is used before porting it: `gliner`'s bi-encoder builds a BiLSTM it never calls.**
  `BiEncoderSpanModel` constructs `rnn` (887,808 parameters in `gliner-bi-edge-v2.0`), and its forward never
  applies it in `gliner` 0.2.30 or 0.2.22; zeroing the weights changes the logits by 0.0. A sequential BiLSTM would
  have needed its own CPU stage in the browser. Zero a layer's weights, or hook its forward, and compare logits
  before writing a kernel for it. (`gliner-browser/run/gpack.py`, the pack's `manifest.json` `dropped`)
