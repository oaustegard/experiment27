+++
id = "ettin-wgsl-train--gradcheck-float32-port-against-float64-not-only"
kind = "gotcha"
title = "Gradcheck a float32 port against float64, not only against PyTorch float32"
source = "2026:ettin-wgsl-train"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2159"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Gradcheck a float32 port against float64, not only against PyTorch float32.** With random LoRA B on all four targets, the WGSL trainer differed from PyTorch float32 by 1.2e-4 in its worst gradient tensor, 50 times its three-target figure, which looked like a bug. Recomputed in float64, the WGSL gradients were within 5.3e-6 and PyTorch's CPU float32 ones within 1.2e-4: the gap was PyTorch's rounding. `m.double()` on the reference model is one line. (`ettin-wgsl-train/run/reference.py f64`, `results/gradcheck_f64.json`)
