+++
id = "bekko-embedding-bench--benchmark-s-instance-set-artifact-worth-keeping"
kind = "gotcha"
title = "A benchmark's instance set is the artifact worth keeping, not its code"
source = "2026:bekko-embedding-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4271"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **A benchmark's instance set is the artifact worth keeping, not its code.**
  mini-CTXBench has now been rebuilt three times at ~3 tool calls each; what was
  lost every time, and what made "reuse the same 7 instances" unsatisfiable, is
  the *list of instances*. Commit the pinned set (issue number, PR number,
  commit sha, gold files, issue body) even when the harness is throwaway —
  without it no two runs are comparable. (`bekko-embedding-bench/instances.json`)
