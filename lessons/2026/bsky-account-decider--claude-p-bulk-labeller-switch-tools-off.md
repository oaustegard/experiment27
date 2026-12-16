+++
id = "bsky-account-decider--claude-p-bulk-labeller-switch-tools-off"
kind = "gotcha"
title = "`claude -p` as a bulk labeller: switch the tools off"
source = "2026:bsky-account-decider"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1992"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`claude -p` as a bulk labeller: switch the tools off.** With `--tools ""` (and `--setting-sources ""
  --strict-mcp-config --no-session-persistence --system-prompt ...`), a Sonnet 5.5 call labelling 5 accounts
  cost $0.04; with the default tools it cost $0.16, the tool definitions riding along on every request.
  `--tools` takes a list, so put another flag after `--tools ""` or it swallows the prompt ("Input must be
  provided"). 1,842 accounts took 15 minutes at 6 parallel calls. (`bsky-account-decider/run/label.py`)
