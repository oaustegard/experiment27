+++
id = "haiku-cc--subagent-s-background-job-dies-subagent"
kind = "gotcha"
title = "A subagent's background job dies with the subagent"
source = "2026:haiku-cc"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1511"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A subagent's background job dies with the subagent.** A long validation started in a
  subagent's background ended when the subagent handed back. Run long validations from the
  coordinator, as the delegate-brief entry under Cross-cutting principles says for jobs.
  (`haiku-cc/RESULTS.md` Finding 12)
