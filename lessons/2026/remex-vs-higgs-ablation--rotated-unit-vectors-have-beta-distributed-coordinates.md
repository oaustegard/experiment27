+++
id = "remex-vs-higgs-ablation--rotated-unit-vectors-have-beta-distributed-coordinates"
kind = "gotcha"
title = "Rotated *unit* vectors have Beta-distributed coordinates, not Gaussian"
source = "2026:remex-vs-higgs-ablation"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3432"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Rotated *unit* vectors have Beta-distributed coordinates, not Gaussian**
  (density ∝ (1−x²)^((d−3)/2)); TurboQuant fits its Lloyd-Max to that Beta.
  Using a Gaussian at σ=1/√d instead costs ≤0.007% excess MSE at 2 bits and
  ≤0.43% at 6 bits for d=100, and ~0% for d ≥ 768 — measured, so you can skip
  the Beta with a citation rather than a hope.
  (`remex-vs-higgs-ablation/beta_check.py`)
