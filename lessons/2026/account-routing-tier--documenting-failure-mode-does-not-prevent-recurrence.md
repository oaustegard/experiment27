+++
id = "account-routing-tier--documenting-failure-mode-does-not-prevent-recurrence"
kind = "gotcha"
title = "Documenting a failure mode does not prevent recurrence — only structure does"
source = "2026:account-routing-tier"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3045"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Documenting a failure mode does not prevent recurrence — only structure
  does.** The "evaluation harness sits inside the corpus it measures" bug has now
  occurred **four times** in this line of work: `code-index-duplication` (the
  harness retrieved itself for 4 of 9 NL queries, worth 2 points of hit@5),
  `hybrid-code-index`, `pr-decision-log`, and `account-routing-tier` — the last
  two *after* it was diagnosed, written up here, and explicitly guarded against
  in an earlier harness. Each new harness is a fresh opportunity to forget. The
  fix that holds is making self-exclusion the default in the corpus builder
  (`hcindex.build_corpus` excluding the caller's own directory) rather than
  something every harness must remember to pass. Generalise: if a rule has to be
  re-applied by hand at each new call site, expect it to be missed at some of
  them, and move it into the callee.
  (`account-routing-tier/RESULTS.md`)
