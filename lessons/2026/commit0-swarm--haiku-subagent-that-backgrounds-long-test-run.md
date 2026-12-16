+++
id = "commit0-swarm--haiku-subagent-that-backgrounds-long-test-run"
kind = "gotcha"
title = "A Haiku subagent that backgrounds a long test run tends to hand back before the run ends"
source = "2026:commit0-swarm"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1465"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A Haiku subagent that backgrounds a long test run tends to hand back
  before the run ends.** On statsmodels, where a test file can take 15
  minutes, fixers started runs in the background, ended their turn, and filed
  "partial, not finished" reports with numbers from stale runs. A
  `SendMessage` telling the agent to continue and to run tests in the
  foreground resumed the work. Put "run tests in the foreground; do not hand
  back while a run is going" in the prompt when a suite is slow.
  (`commit0-swarm` Round 4)
