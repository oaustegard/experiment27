+++
id = "account-index-corpora--per-repo-corpus-result-does-not-survive"
kind = "gotcha"
title = "A per-repo corpus result does not survive the move to account scale unchanged — the same corpus can invert"
source = "2026:account-index-corpora"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2954"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A per-repo corpus result does not survive the move to account scale
  unchanged — the same corpus can invert.** Tombstones measured +19% and 0/6 ->
  6/6 on `remax`, a library whose deletions are hand-written source. Account-wide
  they are +11.8% nominal but **~94% deleted machine-generated data**:
  claude-workspace contributes 1,484 tombstone chunks against a 232-chunk working
  tree, of which ~23 are prose or source. A repo that generates data files and
  later deletes them has a deletion record dominated by them, and no per-repo
  measurement on a library-shaped repo can see that. Two mechanisms only visible
  at account scale: relocation detection must compare **across** repos (a
  migration deletes in one and lands in another — 540 files here), and candidate
  matching must be restricted (by basename) or the guard is O(dead x live).
  PR bodies do transfer: +3.2%, and the median-body-length condition holds.
  (`account-index-corpora/RESULTS.md`)
