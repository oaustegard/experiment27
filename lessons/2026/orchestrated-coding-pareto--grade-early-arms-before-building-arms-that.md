+++
id = "orchestrated-coding-pareto--grade-early-arms-before-building-arms-that"
kind = "method"
title = "Grade early arms before building arms that depend on them"
source = "2026:orchestrated-coding-pareto"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5306"
section = "Not done"
tags = []
supersedes = []
+++
### Grade early arms before building arms that depend on them

Task-difficulty ceilings are invisible until graded. `orchestrated-coding-pareto`
planned retry/orchestration arms seeded from a cheap model's failures; grading the
first six landed solutions mid-run (rather than after all arms) showed 6/6 passes
and forced two difficulty escalations while generation for later arms had not yet
been paid for. Had grading waited for the full matrix, the whole run would have
produced an undiagnostic null. Corollary: retry-style arms should state up front
what happens when the failure set is empty — "vacuous" is a reportable outcome,
not a broken pipeline.
