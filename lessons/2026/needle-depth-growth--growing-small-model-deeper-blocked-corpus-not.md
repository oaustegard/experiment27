+++
id = "needle-depth-growth--growing-small-model-deeper-blocked-corpus-not"
kind = "gotcha"
title = "Growing a small model deeper is blocked by the corpus, not the checkpoint"
source = "2026:needle-depth-growth"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2653"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Growing a small model deeper is blocked by the corpus, not the checkpoint.**
  The grown layers contribute exactly nothing until trained, and training them is
  full-parameter pretraining: a LoRA-only trainer cannot express it, and 800
  templated task rows do not fit 4.4M newly-added parameters. Before reaching for
  depth up-scaling on a shipped small model, price the pretraining run — the
  surgery is the cheap half by two or three orders of magnitude. Related: check
  the architecture's own depth ablation first, which for this family is U-shaped
  at iso-param with a 20-layer optimum at d_model 512 while the shipped model is
  already at 27. (`needle-depth-growth/README.md`)
