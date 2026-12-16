+++
id = "transcript-assessor--delegating-context-pretooluse-hook-appends-about-20k"
kind = "gotcha"
title = "The `delegating-with-context` PreToolUse hook appends about 20K tokens of the parent session to every Agent prompt unless the prompt contains `[no-context]`"
source = "2026:transcript-assessor"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1880"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **The `delegating-with-context` PreToolUse hook appends about 20K tokens of the parent
  session to every Agent prompt unless the prompt contains `[no-context]`.** For eval or
  judging subagents that is contamination: the judge sees the parent's discussion of the
  very items it is scoring. Put `[no-context]` in every judge prompt and check the hook's
  `appended N of M chunks` note in the tool result. The harness also caps concurrent
  subagents at 20; a 21st launch errors rather than queues. (`transcript-assessor/`)
