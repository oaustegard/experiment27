+++
id = "commit0-swarm--parametrised-pytest-ids-can-embed-clock"
kind = "gotcha"
title = "Parametrised pytest ids can embed the clock"
source = "2026:commit0-swarm"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1417"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Parametrised pytest ids can embed the clock.** marshmallow builds a test
  id from `datetime.now()`, so certification and grading named the same test
  differently and a correct implementation "failed" two tests. Normalise digit
  runs inside the brackets before matching ids across runs.
  (`commit0-swarm/harness/run.py` `param_key`)
