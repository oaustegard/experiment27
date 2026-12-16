+++
id = "account-index-corpora--depth-n-clone-buys-arbitrary-fraction-deletion"
kind = "gotcha"
title = "`--depth N` on a clone buys an arbitrary fraction of the deletion record, not a cheap one"
source = "2026:account-index-corpora"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2977"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **`--depth N` on a clone buys an arbitrary fraction of the deletion record,
  not a cheap one.** `git log --diff-filter=D` sees only the grafted window, so
  shallow-clone deletion coverage is a function of the repo's commit rate rather
  than of anything chosen: `--depth 50` found **2 of 18** deletions in one repo
  and 640 of 644 in another. It is also not saving anything — depth 1, depth 50
  and a full clone measured 6.5 s / 7.3 s / 7.4 s summed over three repos, with
  no consistent sign, because fixed per-clone overhead dominates the extra
  bytes. If history is needed, take all of it; if it is not, take depth 1. The
  middle is a number that looks tuned and is not.
  (`account-index-corpora/RESULTS.md`)
