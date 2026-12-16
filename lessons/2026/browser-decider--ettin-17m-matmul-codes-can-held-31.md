+++
id = "browser-decider--ettin-17m-matmul-codes-can-held-31"
kind = "negative"
title = "Ettin-17m matmul codes can be held to ±31 (browser-decider)"
source = "2026:browser-decider"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4903"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### Ettin-17m matmul codes can be held to ±31 (browser-decider)

On three fresh checkpoints packed from fp32, ±31 per-column int8 codes cost 0.002 accuracy against ±63
(within seed spread) and cut the matmuls' brotli bytes 3.05 to 2.55 MB. Halving existing ±63 codes
instead of requantizing from fp32 overstated the cost fourfold (0.0085).
(`browser-decider/results/quant_levels-summary.json`)
