+++
id = "swe-ladder--retry-versus-escalation-real-swe-tasks-measure"
kind = "method"
title = "Retry versus escalation on real SWE tasks: measure the feedback before the model"
source = "2026:swe-ladder"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5929"
section = "Not done"
tags = []
supersedes = []
+++
### Retry versus escalation on real SWE tasks: measure the feedback before the model

`swe-ladder/RESULTS.md`, SWE-bench Verified django + sympy, the 39 tasks Haiku 5.5
missed out of 295. Resolved by arm: Haiku again with issue text only 8/39, Sonnet 5.5
with issue text only 17/39, Haiku with the failing tests' names and tracebacks 30/39,
Sonnet with the same 34/39. The failure output added 22 tasks for Haiku; switching
models added 9 without it and 4 with it, at 9.4× the per-spawn cost. Neither
no-feedback arm solved a task its feedback counterpart missed. Before paying for a
bigger model at the second rung, check what signal the second rung gets. The
feedback in that experiment was the hidden test suite, so it bounds what a real
verifier can supply.
