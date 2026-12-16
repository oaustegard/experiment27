+++
id = "nl2sh-instantiate--leading-token-routing-metric-can-overstate-functional"
kind = "gotcha"
title = "A leading-token routing metric can overstate functional correctness by ~8x — measure execution once before building on the proxy"
source = "2026:nl2sh-instantiate"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3611"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A leading-token routing metric can overstate functional correctness by ~8x
  — measure execution once before building on the proxy.** Gemma 3 270M
  zero-shot scores routing 0.427 on the cyber eval and **functional accuracy
  0.055** over the same 164 rows (0.250 over the 36 rows execution can decide).
  That lands on the estimate arrived at by reading every stage-1 output by hand.
  (`nl2sh-instantiate/funceq_ext.py`)
