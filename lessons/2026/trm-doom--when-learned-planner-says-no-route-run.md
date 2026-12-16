+++
id = "trm-doom--when-learned-planner-says-no-route-run"
kind = "gotcha"
title = "When a learned planner says \"no route\", run exact search on the same input before blaming the model"
source = "2026:trm-doom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2252"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **When a learned planner says "no route", run exact search on the same input before blaming the model.** In the TRM DOOM
  bot, BFS agreed with 204 of 220 empty plans: the stalls were targets that were unreachable at that moment, a
  target-selection problem that a better model would not have fixed. Logging the check costs one BFS per empty plan.
  (`trm-doom/RESULTS.md` finding 3)
