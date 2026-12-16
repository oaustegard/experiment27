+++
id = "remex-vs-higgs-ablation--lloyd-monotone-so-refinement-can-t-worse"
kind = "gotcha"
title = "\"Lloyd is monotone, so refinement can't be worse\" is false as usually coded"
source = "2026:remex-vs-higgs-ablation"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3362"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **"Lloyd is monotone, so refinement can't be worse" is false as usually
  coded.** Lloyd is monotone in *training* distortion; if you select or report
  on *held-out* distortion, refinement really can land worse than its own
  starting point — the train/held-out gap reaches ~14% at 61 samples per
  codepoint. If you want the bound "never worse than X", X must be in the
  candidate set and scored on the same held-out stream as everything else.
  Select and report on *different* seeds while you are at it.
  (`remex-vs-higgs-ablation/grids.py::train_gaussian_grid`)
