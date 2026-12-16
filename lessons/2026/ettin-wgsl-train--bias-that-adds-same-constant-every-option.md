+++
id = "ettin-wgsl-train--bias-that-adds-same-constant-every-option"
kind = "gotcha"
title = "A bias that adds the same constant to every option's logit has a zero gradient under a per-question softmax, and AdamW moves it anyway"
source = "2026:ettin-wgsl-train"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2158"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A bias that adds the same constant to every option's logit has a zero gradient under a per-question softmax, and AdamW moves it anyway.** In browser-decider's head the last Linear's bias and the LayerNorm bias before it both cancel in the segment softmax; PyTorch's own gradients for them are float noise (about 1e-8), so a gradient check that divides by them reports errors of 400% or more. Leave tensors whose reference gradient is under about 1e-6 of the total norm out of relative errors. AdamW divides a gradient by its own running size, so these parameters drift by about the learning rate per step on noise, in PyTorch and in any faithful port. (`ettin-wgsl-train/RESULTS.md` finding 4)
