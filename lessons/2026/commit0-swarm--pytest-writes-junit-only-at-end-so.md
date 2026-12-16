+++
id = "commit0-swarm--pytest-writes-junit-only-at-end-so"
kind = "gotcha"
title = "pytest writes junit only at the end, so one crash in a long suite loses every outcome"
source = "2026:commit0-swarm"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1458"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **pytest writes junit only at the end, so one crash in a long suite loses
  every outcome.** Two whole-suite statsmodels grades (17,667 tests) were
  killed partway (one by the 90-minute cap at 99%, one by the `pkill` above)
  and reported nothing. Run one `tests` directory per pytest invocation, each
  with its own junit, and add a per-test timeout (`pytest-timeout`) so one hung
  test fails alone instead of carrying the suite past its cap.
  (`commit0-swarm/harness/workspace.py` `_run_chunked`)
