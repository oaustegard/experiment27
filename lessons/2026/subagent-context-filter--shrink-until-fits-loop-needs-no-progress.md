+++
id = "subagent-context-filter--shrink-until-fits-loop-needs-no-progress"
kind = "gotcha"
title = "A shrink-until-it-fits loop needs a no-progress exit, not a size test"
source = "2026:subagent-context-filter"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1875"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A shrink-until-it-fits loop needs a no-progress exit, not a size test.** `clip(x, 20)` returns
  25 characters ("15 + ' […] ' + 5"), so a loop that clipped an index until every entry was at most
  24 characters never ended once the index outgrew its budget. It hung the shipped filter on every
  session over ~500 chunks, and the hook's timeout turned that into a delegation with no context and no visible
  error. Compare the state before and after each pass. (`subagent-context-filter/jevfilter.py`)
