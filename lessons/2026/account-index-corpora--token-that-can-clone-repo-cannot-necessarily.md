+++
id = "account-index-corpora--token-that-can-clone-repo-cannot-necessarily"
kind = "gotcha"
title = "A token that can clone a repo cannot necessarily read its pull requests, and the build will not notice"
source = "2026:account-index-corpora"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2967"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A token that can clone a repo cannot necessarily read its pull requests, and
  the build will not notice.** Indexing merged PR bodies account-wide fetched 53
  of 65 repos; the other 12 returned `HTTPError` on `/pulls` while cloning fine
  in the same run, because the PAT carries contents read but not pull-request
  read on them. The corpus came out ~18% short with every other signal green.
  Two things made it visible rather than silent: the fetch degrades per repo
  instead of failing the run, and it emits a `::warning::` naming the count. Any
  corpus assembled from an API needs both — degrade *and* announce — because a
  smaller corpus still builds, still verifies, and still answers.
  (`account-index-corpora/RESULTS.md`)
