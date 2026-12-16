+++
id = "needle-tool-naming--uniform-mutually-parallel-tool-names-flatten-calibrated"
kind = "gotcha"
title = "Uniform, mutually-parallel tool names flatten a calibrated confidence head even when accuracy is unchanged — check the gate after any schema edit, not just the accuracy"
source = "2026:needle-tool-naming"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2684"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Uniform, mutually-parallel tool names flatten a calibrated confidence head
  even when accuracy is unchanged — check the gate after any schema edit, not
  just the accuracy.** The rule-written naming above matched baseline accuracy
  exactly and dropped confidence separation (mean on correct minus mean on wrong)
  from **0.191 to 0.101**, because mean confidence on *wrong* calls rose 0.392 ->
  0.480. For a model whose deployment case is act-above-threshold-escalate-below,
  that is a straight regression delivered by a change that looks free in the
  accuracy column. The mirror case is informative too: when a tool's name and its
  description disagree, the model can still answer correctly off the description
  and its confidence collapses (0.584 -> 0.167 on the same query).
  (`needle-tool-naming/RESULTS.md`)
