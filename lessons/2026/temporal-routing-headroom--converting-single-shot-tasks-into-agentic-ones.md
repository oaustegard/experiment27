+++
id = "temporal-routing-headroom--converting-single-shot-tasks-into-agentic-ones"
kind = "gotcha"
title = "Converting single-shot tasks into agentic ones changes the search, not the difficulty — check the cheap tier can still fail before building a routing experiment on them"
source = "2026:temporal-routing-headroom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4111"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Converting single-shot tasks into agentic ones changes the search, not the
  difficulty — check the cheap tier can still fail before building a routing experiment
  on them.** `temporal-routing-headroom` rebuilt `orchestrated-coding-pareto`'s 14 tasks
  as repos with seeded bugs. The set was supposed to carry a difficulty gradient to route
  over. Sonnet 5 at effort low solved 14/14 and Opus 5 at effort high 13/14, so the oracle
  router reduced to the all-weak arm and no decision was left to condition on. This is the same
  ceiling that made that experiment's round-0 orchestration arms vacuous. A one-replicate
  pilot costs an eighth of the full run and is the cheapest way to find it: any routing,
  cascade, or escalation experiment should measure the weak arm's failure rate first,
  because a cheap tier that never fails makes every such design unmeasurable.
  (`temporal-routing-headroom/RESULTS.md`)
