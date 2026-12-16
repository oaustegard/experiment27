+++
id = "trm-doom--recursive-model-that-must-learn-bfs-grid"
kind = "gotcha"
title = "A recursive model that must learn BFS on a grid: use a 3×3 conv as the token mixer, not attention"
source = "2026:trm-doom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2235"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A recursive model that must learn BFS on a grid: use a 3×3 conv as the token mixer, not attention.** TRM
  (arXiv 2510.04871) with attention (learned positions plus a 2D relative bias) reached 1.7% exact on 32×32
  shortest-route labels after 4000 steps at 1.8 steps/s on an A100; the same recursion with a 3×3 conv ran 7.2 steps/s
  and reached 27% by step 5000 and 94% by 60k. Learning was flat for the first ~3000 steps, then took off: judge a run
  after the knee, not before. Keep token embeddings and a learned position table at the same scale (√d-scaled
  embeddings drowned a 0.02-std table). (`trm-doom/RESULTS.md`)
