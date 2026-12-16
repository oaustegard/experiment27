+++
id = "ettin-wgsl-train--check-gpu-trainer-against-whole-seeded-run"
kind = "gotcha"
title = "Check a GPU trainer against a whole seeded run, not only one batch's gradients"
source = "2026:ettin-wgsl-train"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2161"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Check a GPU trainer against a whole seeded run, not only one batch's gradients.** Export the initial adapter and the batch order from a seeded PyTorch run, replay them on the GPU and compare the loss of every step. A one-batch gradcheck passed on both SwiftShader and Metal while the first real run was NaN from step 2, because the learning-rate schedule read a key the fixture did not have; the step-by-step replay then matched to 4.6e-7 and makes any schedule, clipping or optimizer-state bug show at the step it starts. (`ettin-wgsl-train/run/reference.py traj`, `web/traj.js`, `run/compare.py`)
