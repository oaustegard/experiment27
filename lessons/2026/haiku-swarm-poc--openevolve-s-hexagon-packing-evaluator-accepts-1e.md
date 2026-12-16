+++
id = "haiku-swarm-poc--openevolve-s-hexagon-packing-evaluator-accepts-1e"
kind = "negative"
title = "OpenEvolve's hexagon-packing evaluator accepts a 1e-9 outer hexagon (haiku-swarm-poc)"
source = "2026:haiku-swarm-poc"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4465"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### OpenEvolve's hexagon-packing evaluator accepts a 1e-9 outer hexagon (haiku-swarm-poc)

`examples/alphaevolve_math_problems/hexagon_packing` tests containment with an absolute 1e-6 tolerance on an
unnormalised cross product, so an outer hexagon of side 1e-9 passes every check and scores ~3.9e9. A buggy
program found it without trying to. Bound the score by geometry (11 unit hexagons need an outer side of at least
the square root of 11) or re-verify with normalised edge distances (`haiku-swarm-poc/jailside/strict_hex.py`).
Any evolutionary search will climb a loophole like this and spend its remaining budget refining it.
