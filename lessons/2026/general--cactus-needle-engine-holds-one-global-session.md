+++
id = "general--cactus-needle-engine-holds-one-global-session"
kind = "gotcha"
title = "The Cactus Needle engine holds one global session per process, so two `needle.Needle` objects do not coexist — every switch between them re-runs `needle_init`"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1537"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **The Cactus Needle engine holds one global session per process, so two
  `needle.Needle` objects do not coexist — every switch between them re-runs
  `needle_init`.** `_bind()` is a no-op only when the agent is already active
  (`needle/__init__.py`), and a tuned `.cact` cannot be unloaded at all: once
  loaded, constructing a base-weights agent raises rather than silently
  answering with the tuned weights. Any design that alternates agents (a
  two-stage router, an A/B comparison in one loop) pays init per turn or needs
  separate processes.
