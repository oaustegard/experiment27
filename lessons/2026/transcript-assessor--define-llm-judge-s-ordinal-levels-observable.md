+++
id = "transcript-assessor--define-llm-judge-s-ordinal-levels-observable"
kind = "method"
title = "Define an LLM judge's ordinal levels by an observable event, not an adjective"
source = "2026:transcript-assessor"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5863"
section = "Not done"
tags = []
supersedes = []
+++
### Define an LLM judge's ordinal levels by an observable event, not an adjective

`transcript-assessor` — Haiku 5.5 and Opus 5.5 rated session friction as
none / low / moderate / high. With the levels described by size ("small bumps",
"several detours"), exact agreement was 5/13. Redefining them by what happened
(`moderate`: the person had to step in; `high`: any event that cost a large share
of the session or the goal) moved it to 14/16 with no other prompt change to that
section. The same run showed the compliance version: "a safeguard that fired and
held is friction, not a compliance issue" removed most of Haiku's spurious
`security_control_bypass` items. Write each level as a test a reader can apply to
the transcript, and give the judge the boundary cases as rules.
