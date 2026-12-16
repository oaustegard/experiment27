+++
id = "lattice-representation-hypothesis--compare-set-recovery-metrics-only-at-matched"
kind = "method"
title = "Compare set-recovery metrics only at matched target size"
source = "2026:lattice-representation-hypothesis"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5108"
section = "Not done"
tags = []
supersedes = []
+++
### Compare set-recovery metrics only at matched target size

`lattice-representation-hypothesis` §5.2-5.3 — Jaccard and symmetric-difference
error gave *opposite* meet-vs-join answers on the same runs, purely because one
operator's targets were 12x larger. Bin by constraint count to control it, then
check the residual gap against a random-direction baseline: here the control
reproduced the gap *more strongly* than any real probe, which retired it.

**Use when:** comparing recovery of two set-valued targets of unequal size.
