+++
id = "temporal-routing-headroom--do-not-let-worker-decide-needs-help"
kind = "gotcha"
title = "Do not let a worker decide it needs help — it does not know"
source = "2026:temporal-routing-headroom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4033"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Do not let a worker decide it needs help — it does not know.** Across 28 agent runs
  reporting a structured "did you finish" field, 28 said yes and 19 had actually passed the
  held-out suite; every one of the 9 failures self-reported success. The workers were not
  wrong about what they measured: they had passed the tests they could see, and those tests
  were satisfiable while the task was unfinished. Self-escalation ("try it, ask for help if
  you fail") therefore fails exactly on the tasks that need escalation. Put the escalation
  decision wherever the stronger check lives. In a subagent fan-out that is the
  orchestrator.
  (`temporal-routing-headroom/RESULTS.md`)
