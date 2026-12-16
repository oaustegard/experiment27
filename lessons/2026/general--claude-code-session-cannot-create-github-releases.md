+++
id = "general--claude-code-session-cannot-create-github-releases"
kind = "gotcha"
title = "A Claude Code session cannot create GitHub releases — the proxy blocks it by policy, not by credential"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1644"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A Claude Code session cannot create GitHub releases — the proxy blocks it by
  policy, not by credential.** `POST /repos/{owner}/{repo}/releases` returns
  *"Creating, editing, or deleting releases is not permitted for this session
  type"* even for an in-scope repo with a PAT that can push commits and open PRs.
  Two adjacent gotchas found on the way: `curl -d @file` sends
  `application/x-www-form-urlencoded`, and the proxy rejects that with *"Form-encoded
  request bodies are not accepted"* — use `--data-binary` plus an explicit
  `Content-Type: application/json`; and `uploads.github.com` answering `400` on a
  bare root GET means the host is **reachable**, not blocked.

  **The fix is to move the privileged step into a `workflow_dispatch` Action.**
  The restriction is on the *session*, not on the repo or the token: an Actions
  run holding the repo's own `GITHUB_TOKEN` with `contents: write` creates
  releases fine. So a session can author and commit the workflow, and a human
  fires it with one click (or `gh workflow run <name>`). That generalizes past
  releases to anything the session type withholds but the repo itself permits —
  and it is strictly better than a documented manual procedure, because the steps
  end up version-controlled, reviewable and re-runnable instead of living in a
  README as commands to paste. Do *not* route a blocked capability through a
  side channel (a Worker on a custom domain, say) to defeat the check itself;
  that is a different thing from running it in a context that legitimately has
  the permission.

  **`workflow_dispatch` alone is not enough, though: it only appears once the
  workflow is on the default branch.** So the very first run is blocked behind a
  merge — and if the person who has to merge is on a phone, so is that. Add
  `on: pull_request: types: [labeled]` gated on a specific label name: a
  `pull_request` run uses the workflow file **from the PR itself**, so it is
  triggerable before merging, and adding a label is one tap in the GitHub mobile
  app where the Actions "Run workflow" form is awkward and `gh` does not exist.
  Have a `needs:`-chained `if: always()` job delete the label afterwards and it
  behaves like a button — re-add to re-run, including to retry a failure. Fork
  PRs get a read-only token, so this does not widen who can fire it.
  (`.github/workflows/repo-index-mirror.yml`)
