+++
id = "code-index-duplication--baseline-scoped-narrower-corpus-than-system-under"
kind = "gotcha"
title = "A baseline scoped to a narrower corpus than the system under test reports improvements as regressions"
source = "2026:code-index-duplication"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3058"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A baseline scoped to a narrower corpus than the system under test reports
  improvements as regressions.** After `repo-index` was extended from `.md` to
  `.md`+`.py`, its keyword benchmark fell 10/10 → 7/10 and looked like a clear
  regression to revert. All three "regressions" were the index returning the
  **definition** instead of a prose mention — `ascii_fold` → `_lib/textnorm.py`,
  `GRID_VERSION` → `remex-vs-higgs-ablation/grids.py` — and the grep arm was
  still pinned to `--glob '*.md'`, so a correct `.py` answer could not score.
  Matched arm: 9/10. Whenever the system's corpus, file types, or candidate set
  changes, re-scope the baseline in the same commit; a frozen baseline silently
  becomes a different question. Related trap in the same tool: a *harness that
  embeds its own queries* joins the corpus it searches — `code-index-duplication/
  run.py` contains all nine NL queries verbatim and retrieved itself in the top 5
  for 4 of 9, worth 2 points of hit@5. (`code-index-duplication/RESULTS.md`)
