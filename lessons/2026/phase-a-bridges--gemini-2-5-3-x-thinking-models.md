+++
id = "phase-a-bridges--gemini-2-5-3-x-thinking-models"
kind = "gotcha"
title = "Gemini 2.5/3.x thinking models eat the whole output budget"
source = "2026:phase-a-bridges"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1739"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Gemini 2.5/3.x thinking models eat the whole output budget.** Where
  `thinkingBudget = 0` *is* accepted, set it for structured-extraction calls or you get
  silent empty responses, not errors. (`phase-a-bridges/RESULTS.md`)
