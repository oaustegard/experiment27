+++
id = "history-tombstone-index--relocated-file-indistinguishable-from-deleted-one-path"
kind = "gotcha"
title = "A relocated file is indistinguishable from a deleted one by path — detect moves by content"
source = "2026:history-tombstone-index"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2879"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A relocated file is indistinguishable from a deleted one by path — detect
  moves by content.** `git log --diff-filter=D` reports a moved file as deleted
  at its old path. Building a "deleted content" corpus from that put **live**
  content into the gone-corpus: 5 of 21 `remax` files had been relocated
  (`src/remax/bench/*` → `bench/*`), inflating the corpus 27% and manufacturing a
  false positive where a *live* `crossover.py` satisfied a query whose gold was
  its deleted path. Detect by content overlap (>50% of non-trivial lines present
  in some live file), not by path or basename — basename matching would wrongly
  drop `src/remax/bench/__init__.py`, which is genuinely gone. General form:
  **when a control arm scores on a query only the treatment should be able to
  answer, suspect the answer key before believing the arm.** That anomaly, not
  inspection, is what surfaced this.
  (`history-tombstone-index/RESULTS.md`)
