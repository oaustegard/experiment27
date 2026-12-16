+++
id = "subagent-context-filter--jev-noul-scores-vary-between-identical-calls"
kind = "gotcha"
title = "Jev Noul scores vary between identical calls enough to reorder a ranking near a cut"
source = "2026:subagent-context-filter"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1867"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Jev Noul scores vary between identical calls enough to reorder a ranking near a cut.** Two arms
  sent the same level-1 state and questions and kept different top-40% segments on 8 of 28 tasks.
  Do not attribute a difference between two Jev-ranked arms to a parameter that did not touch that
  call; run the same request twice before reading small gaps. (`subagent-context-filter/`)
