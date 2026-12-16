+++
id = "subagent-context-filter--claude-code-transcripts-ismeta-marks-harness-injected"
kind = "method"
title = "Claude Code transcripts: `isMeta` marks harness-injected user turns"
source = "2026:subagent-context-filter"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5826"
section = "Not done"
tags = []
supersedes = []
+++
### Claude Code transcripts: `isMeta` marks harness-injected user turns

In a session JSONL, skill bodies, stop-hook feedback and messages from peer
agents are `type: user` records with `isMeta: true`. Anything that treats user
turns as the human's words (force-keeping them, mining corrections) has to
exclude them; a 114k-character skill body is otherwise the longest "user
message" in the session. `claude -p --output-format json` puts per-run token
totals in `modelUsage`; the top-level `usage` is the last model call only.
(`subagent-context-filter/ERRORS.md` #1, #3)
