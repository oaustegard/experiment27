+++
id = "remex-vs-higgs-ablation--lloyd-lbg-from-random-init-converges-grids"
kind = "gotcha"
title = "Lloyd/LBG from a random init converges to grids WORSE than the scalar quantizer at high rate"
source = "2026:remex-vs-higgs-ablation"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3348"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Lloyd/LBG from a random init converges to grids WORSE than the scalar
  quantizer at high rate.** Seed it from the product of optimal scalar
  quantizers instead. Trained on N(0,I₂) at 6 bits, random-init Lloyd gave
  held-out MSE/dim 0.000828 against scalar Lloyd-Max's 0.000644 — 29% worse,
  and 87% worse at 8 bits. More samples do not fix it (48 → 1,953 per
  codepoint only moved 0.000854 → 0.000769) and neither does a lattice init: a
  tuned A2 hexagonal ball scored 0.000916, because a *uniform-density* lattice
  is the wrong construction for a Gaussian at fixed rate — optimal point
  density goes as f^(m/(m+2)), which scalar Lloyd-Max already has and a
  lattice ball does not. The fix is one line: `product_init(bits, m)` has
  exactly (2^bits)^m points, so it is a legal starting codebook, and Lloyd
  from there is monotone. Keep the unrefined product grid as a *candidate*
  too, not just as an init — see the next entry.
  (`remex-vs-higgs-ablation/grids.py`)
