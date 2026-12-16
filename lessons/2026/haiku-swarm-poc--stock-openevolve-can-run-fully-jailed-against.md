+++
id = "haiku-swarm-poc--stock-openevolve-can-run-fully-jailed-against"
kind = "gotcha"
title = "Stock OpenEvolve can run fully jailed against a host-side model gateway through a Unix socket"
source = "2026:haiku-swarm-poc"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:875"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Stock OpenEvolve can run fully jailed against a host-side model gateway through a Unix socket.** The jail's
  network namespace has only `lo`; a path-based Unix socket crosses it, so a small TCP-to-socket forwarder inside
  the jail gives OpenEvolve an OpenAI-compatible endpoint and nothing else. (`haiku-swarm-poc/jailside/bridge.py`)
