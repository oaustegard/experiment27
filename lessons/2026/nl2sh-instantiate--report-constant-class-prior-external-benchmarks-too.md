+++
id = "nl2sh-instantiate--report-constant-class-prior-external-benchmarks-too"
kind = "gotcha"
title = "Report the constant-class prior for *external* benchmarks too, not only for evals you built"
source = "2026:nl2sh-instantiate"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3604"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Report the constant-class prior for *external* benchmarks too, not only for
  evals you built.** NL2SH-ALFA's test split is 109 `find` rows out of 300 — an
  always-`find` baseline scores **0.393** on the 270-row leak-free slice, so a
  0.911 headline is mostly skew. NL2Bash leans the same way (0.603). The
  non-`find` slice is the column that carries information, and it moves far
  less: 0.854 vs 0.866 between the two arms.
  (`nl2sh-instantiate/alfa_prep.py`, `RESULTS.md`)
