+++
id = "general--sys-path-hardcoded-home-user-claude-workspace"
kind = "gotcha"
title = "`sys.path` hardcoded to `/home/user/claude-workspace`"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1787"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`sys.path` hardcoded to `/home/user/claude-workspace`** — 32 `.py` files
  across 13 experiments still point at the pre-migration layout, which no longer
  exists. See "Migration breakage" below.
