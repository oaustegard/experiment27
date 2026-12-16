+++
id = "lensvlm-select-expand--subagent-that-eval-participant-needs-no-context"
kind = "gotcha"
title = "A subagent that is an eval participant needs `[no-context]` in its prompt"
source = "2026:lensvlm-select-expand"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1489"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A subagent that is an eval participant needs `[no-context]` in its
  prompt.** The workspace's `delegating-with-context` PreToolUse hook appends
  whatever parts of the parent transcript it judges relevant, and a parent that
  has printed gold labels (a build log, a manifest) can hand them to the
  subject. (`lensvlm-select-expand/agent_prompt.md`)
