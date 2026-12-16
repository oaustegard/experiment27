+++
id = "subagent-context-filter--claude-tokenizes-session-transcripts-at-about-2"
kind = "gotcha"
title = "Claude tokenizes session transcripts at about 2.3 characters per token"
source = "2026:subagent-context-filter"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1871"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Claude tokenizes session transcripts at about 2.3 characters per token.** A 581-chunk session
  rendered to 890k characters counted 391k tokens on Sonnet 5.5, so a budget estimated at 3.3 chars
  per token is about 40% over its nominal size in real tokens. Jev counts its own tokens and was not
  affected. (`subagent-context-filter/`)
