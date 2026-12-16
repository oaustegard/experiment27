+++
id = "commit0-swarm--concurrent-agents-share-one-process-table-one"
kind = "gotcha"
title = "Concurrent agents share one process table, and one `pkill` reaches all of them"
source = "2026:commit0-swarm"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1451"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Concurrent agents share one process table, and one `pkill` reaches all of
  them.** A statsmodels continuation agent ran `pkill -f "pytest -n"` to clear
  its own stalled run; the pattern also matched the grader's pytest and other
  agents' runs, and a whole-suite grade died at 19% with no output. Tell every
  agent in a shared container never to kill a process it did not start, and
  build the grader so one lost process costs one chunk. (`commit0-swarm`
  Round 4)
