+++
id = "neomme-remex-quant--resumed-bench-must-rebuild-fidelity-reference-from"
kind = "gotcha"
title = "A resumed bench must rebuild its fidelity reference from the reference arm, not from the first arm it happens to compute"
source = "2026:neomme-remex-quant"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3282"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A resumed bench must rebuild its fidelity reference from the reference
  arm, not from the first arm it happens to compute.** `bench.py` set
  `ref_late` to the tops of whichever late arm ran first; on a resume that was
  remex 1-bit, so seven arms' top-10 overlaps were measured against the wrong
  ruler (nDCG unaffected). Tell-tale: the reference arm itself shows `fid None`
  and the others show implausibly low overlap. If the reference is cheap,
  recompute it silently on resume; if not, persist its tops next to the
  per-query scores. (`neomme-remex-quant/ERRORS.md` #4)
