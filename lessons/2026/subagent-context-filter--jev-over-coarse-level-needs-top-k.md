+++
id = "subagent-context-filter--jev-over-coarse-level-needs-top-k"
kind = "gotcha"
title = "Jev over a coarse level needs a top-k budget, not a score threshold"
source = "2026:subagent-context-filter"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1862"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Jev over a coarse level needs a top-k budget, not a score threshold.** Scoring session segments
  from short digests, every segment of a single-topic session scored 0.57 or more for its task, so a
  0.3 threshold kept all of them and the hierarchy pruned nothing. Keeping the top 40% (at least 3)
  pruned 79 chunks to 31 candidates without losing recall. Same budget-per-level rule as DecisionRAG
  (arXiv 2610.35868). (`subagent-context-filter/hierfilter.py`)
