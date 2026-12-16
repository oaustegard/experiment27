+++
id = "remex-vs-higgs-ablation--key-cache-method-not-just-problem"
kind = "gotcha"
title = "Key a cache on the METHOD, not just on the problem"
source = "2026:remex-vs-higgs-ablation"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4283"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Key a cache on the METHOD, not just on the problem.** A grid cache keyed
  `(m, K)` silently served codebooks trained by an older, worse procedure after
  the trainer was fixed — and the stale file was 87% worse than the baseline it
  was supposed to beat, which would have produced a confidently wrong published
  result. It survived a `rm -rf` of the cache because a background job that was
  being killed rewrote it moments after the delete, so it was identifiable only
  by its *schema* (an extra key the new writer does not emit). Put a
  `VERSION` constant in the filename **and** inside the file, and delete on
  mismatch rather than trusting. Bump it whenever the procedure changes.
  (`remex-vs-higgs-ablation/grids.py::GRID_VERSION`)
