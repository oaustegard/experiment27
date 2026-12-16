+++
id = "meta2-paperwatch--claude-p-you-ve-hit-your-org"
kind = "gotcha"
title = "`claude -p` \"You've hit your org's monthly spend limit\" can be the account's weekly per-model limit"
source = "2026:meta2-paperwatch"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:869"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`claude -p` "You've hit your org's monthly spend limit" can be the account's weekly per-model limit.** On a
  consumer account the message names an org cap, but its own text gives the weekly reset date. On 2026-11-12 it
  blocked Opus while Haiku and Sonnet children kept working, so probe the other tiers with a one-token call
  before stopping a pipeline. Checkpoint per call, so the stage can resume on another model. (`meta2-paperwatch/offline.py`)
