+++
id = "embedding-inversion--git-add-b-results-json-stages-nothing"
kind = "gotcha"
title = "`git add a b results_*.json` stages nothing at all while the glob matches no file — git rejects the whole pathspec list, not just the bad member"
source = "2026:embedding-inversion"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1515"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`git add a b results_*.json` stages nothing at all while the glob matches
  no file — git rejects the whole pathspec list, not just the bad member.** A
  driver's per-stage commit was a silent no-op for three stages. One `git add`
  per path, guarded by `[ -e "$f" ]`. (`embedding-inversion/ERRORS.md` #2)
