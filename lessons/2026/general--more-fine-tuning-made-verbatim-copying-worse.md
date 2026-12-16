+++
id = "general--more-fine-tuning-made-verbatim-copying-worse"
kind = "gotcha"
title = "More fine-tuning made verbatim copying worse while training loss kept falling"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2618"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **More fine-tuning made verbatim copying worse while training loss kept
  falling** — 0.561 at one epoch to 0.512 at three, train loss 0.0001. Fitting
  the training set's identifiers is not the same operation as transcribing an
  unseen one, and nothing in the loss distinguishes them.
