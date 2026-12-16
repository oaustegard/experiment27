+++
id = "monad-layer-parallel--layer-level-speculation-wide-parallel-groups-do"
kind = "negative"
title = "Layer-level speculation and wide parallel groups do not cut depth for free (monad-layer-parallel)"
source = "2026:monad-layer-parallel"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4862"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### Layer-level speculation and wide parallel groups do not cut depth for free (monad-layer-parallel)

Parareal over depth (guess segment outputs with a cheap parallel pass, correct with the exact layers from all guesses at
once) converges only one segment per iteration on Monad, because the attention sink makes coarse guesses wildly wrong, so it
costs at least as many layer steps as running in order. Running groups of three or four layers in parallel costs more KL per
layer of depth saved than pairs (depth 48: pairs 0.18, triples 0.26). Pairs are the only grouping worth trying.
`monad-layer-parallel/results/depth_probe.json`.
