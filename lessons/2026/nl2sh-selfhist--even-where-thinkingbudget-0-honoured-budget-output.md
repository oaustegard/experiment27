+++
id = "nl2sh-selfhist--even-where-thinkingbudget-0-honoured-budget-output"
kind = "gotcha"
title = "Even where `thinkingBudget: 0` is honoured, budget the OUTPUT tokens generously — a short answer can still be truncated"
source = "2026:nl2sh-selfhist"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1714"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Even where `thinkingBudget: 0` is honoured, budget the OUTPUT tokens
  generously — a short answer can still be truncated.** On gemini-3.7-flash with
  `thinkingBudget: 0`, a one-sentence request generated at `maxOutputTokens=120`
  came back as *"Go to my"* / *"Show all files and"* — cut after ~3 words — while
  the identical call at `maxOutputTokens=512` returned the full sentence. So the
  120-token window was consumed by something other than the visible answer even
  with thinking nominally off. The practical rule: for a short structured output,
  set `maxOutputTokens` to several hundred, not to a tight bound around the
  expected length, and re-check the finishReason. Measured 2026-08-19 across 39
  command-to-NL generations, where the tight bound silently truncated the ones
  with the shortest answers. (`nl2sh-selfhist/gen_nl.py`)
