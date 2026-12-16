+++
id = "remex-vs-higgs-ablation--exonerate-instrument-before-blaming-subject"
kind = "gotcha"
title = "Exonerate the instrument before blaming the subject"
source = "2026:remex-vs-higgs-ablation"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4293"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Exonerate the instrument before blaming the subject** — principle 1 applied
  to measurement. When a sampled/empirical metric disagrees with theory, first
  find a *degenerate case where the two must agree by construction* and check
  there. An m-dimensional product of scalar quantizer levels must score exactly
  the closed-form scalar MSE under nearest-neighbour assignment, because NN on
  a product grid decomposes per coordinate; agreement to 3 significant figures
  at 2/4/6 bits proved a KD-tree MSE harness correct and left the trained grid
  as the only suspect. Cheap, and it converts "one of these two things is
  broken" into "this one thing is broken".
  (`remex-vs-higgs-ablation/calibrate.py::g0_measurement_path`)
