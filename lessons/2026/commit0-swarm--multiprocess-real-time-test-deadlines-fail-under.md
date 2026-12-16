+++
id = "commit0-swarm--multiprocess-real-time-test-deadlines-fail-under"
kind = "gotcha"
title = "Multiprocess and real-time test deadlines fail under agent load"
source = "2026:commit0-swarm"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1422"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Multiprocess and real-time test deadlines fail under agent load.**
  portalocker's 0.2–1.1 s deadlines and simpy's real-time tests failed with 20
  concurrent agents on 4 vCPU and passed idle on the same code. Grade
  timing-sensitive suites on an idle machine, best of three.
  (`commit0-swarm/RESULTS.md` Finding 1)
