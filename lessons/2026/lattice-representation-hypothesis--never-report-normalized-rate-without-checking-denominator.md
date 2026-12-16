+++
id = "lattice-representation-hypothesis--never-report-normalized-rate-without-checking-denominator"
kind = "method"
title = "Never report a normalized rate without checking its denominator"
source = "2026:lattice-representation-hypothesis"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5099"
section = "Not done"
tags = []
supersedes = []
+++
### Never report a normalized rate without checking its denominator

`lattice-representation-hypothesis` Arm A — join overshoot falls 0.60 -> 0.20 as
embedding dimension drops when normalized by |join|, and rises 0.28 -> 0.61 over
the same sweep when normalized by objects at risk (Spearman -1.000). The first
normalization is the natural one and gives the wrong conclusion ("low dimension
is benign"); the denominator was growing 5x. Plot both or state which you chose
and why.
