+++
id = "temporal-routing-headroom--oracle-over-solo-arms-not-upper-bound"
kind = "gotcha"
title = "An oracle over solo arms is not an upper bound on a cascade, and calling it one will make you stop too early"
source = "2026:temporal-routing-headroom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4015"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **An oracle over solo arms is not an upper bound on a cascade, and calling it one will
  make you stop too early.** `temporal-routing-headroom` computed an oracle router (send
  each task to the cheap tier iff the cheap tier solves it) at 0.47x the cost of always
  using the expensive tier, and treated it as the ceiling any router could reach. A
  Sonnet-to-Opus ladder then landed at 0.76x cost while solving 13 of 14 tasks against the
  oracle's 10, because rung 2 receives the first attempt and the failing assertions and is
  therefore a different, stronger operation than a cold run of the same model. Oracle
  ratios bound routing BETWEEN arms; they say nothing about a pipeline that composes them.
  (`temporal-routing-headroom/RESULTS.md`, `data/analysis_ladder.json`)
