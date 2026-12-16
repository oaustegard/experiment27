+++
id = "account-index-corpora--corpus-that-does-not-come-from-your"
kind = "gotcha"
title = "A corpus that does not come from your file walker must re-implement your file walker's exclusions — or it will index exactly what you configured out"
source = "2026:account-index-corpora"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2942"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A corpus that does not come from your file walker must re-implement your
  file walker's exclusions — or it will index exactly what you configured out.**
  Adding a tombstone corpus (deleted files, recovered at their last living
  revision) to the account index first measured **74,822 chunks against a
  13,257-chunk working tree**: 1.7x the entire live index, from three repos. A
  deleted path gets no `stat()` and no `rglob`, so extension, `skip_dirs`,
  `skip_names`, the repo's own `exclude` list and the size cap all silently stop
  applying, and a 767,692-line deleted embedding dump enters a corpus the live
  index refuses at 1 MiB. Filtered, 47x smaller. The same trap is waiting for any
  corpus assembled from git history, an API, or a database rather than from
  `discover()`. Extract the predicate and call it from both.
  (`account-index-corpora/RESULTS.md`)
