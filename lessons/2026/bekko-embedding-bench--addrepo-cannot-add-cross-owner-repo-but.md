+++
id = "bekko-embedding-bench--addrepo-cannot-add-cross-owner-repo-but"
kind = "gotcha"
title = "`add_repo` cannot add a cross-owner repo, but `git clone` and `mcp__github__search_*` still reach it — and that is enough to build a PR-gold benchmark"
source = "2026:bekko-embedding-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1678"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`add_repo` cannot add a cross-owner repo, but `git clone` and
  `mcp__github__search_*` still reach it — and that is enough to build a
  PR-gold benchmark.** A session pinned to one owner gets
  `cross-tier adds are not supported in v1`, after which
  `api.github.com/repos/<other-owner>/*` 403s and `mcp__github__issue_read`
  refuses. What still works, unscoped: `git clone` of the public repo (full
  history), and `mcp__github__search_issues` / `search_pull_requests`, which
  return **full issue and PR bodies**. So mine gold from git rather than the
  API: a squash-merging repo (scikit-learn) puts each PR on one commit whose
  subject ends `(#NNNNN)` and whose diff *is* the PR diff. Recover issue
  bodies by bounding the issue number between neighbouring PRs' commit dates
  and date-windowing a search. Large search results are persisted to a file
  by the harness — parse them with a script instead of reading them into
  context, or paging a few hundred PRs will cost more tokens than the
  experiment. (`bekko-embedding-bench`)
