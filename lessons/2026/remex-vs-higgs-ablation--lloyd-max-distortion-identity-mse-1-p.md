+++
id = "remex-vs-higgs-ablation--lloyd-max-distortion-identity-mse-1-p"
kind = "gotcha"
title = "The Lloyd-Max distortion identity MSE = 1 − Σpᵢyᵢ² is only valid AT the fixed point"
source = "2026:remex-vs-higgs-ablation"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3370"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **The Lloyd-Max distortion identity MSE = 1 − Σpᵢyᵢ² is only valid AT the
  fixed point.** Recomputing the cell probabilities from freshly updated levels
  evaluates it slightly off the fixed point. Harmless where Lloyd has
  converged; at 8 bits it has not (20k iterations still leave
  max|level − centroid| ≈ 5e-6) and the identity returned 4.791e-5 against a
  true 4.127e-5 — **16% high**. Integrate the distortion directly. Note the
  failure direction: an inflated scalar baseline makes a "the fancy method
  beats scalar" gate *more permissive*, and Max (1960)'s published table stops
  at 5 bits so a table-comparison check cannot catch it.
  (`remex-vs-higgs-ablation/grids.py::lloyd_max_1d`)
