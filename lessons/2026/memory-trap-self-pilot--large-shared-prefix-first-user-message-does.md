+++
id = "memory-trap-self-pilot--large-shared-prefix-first-user-message-does"
kind = "gotcha"
title = "A large shared prefix in the first user message does not cache across `claude -p` processes"
source = "2026:memory-trap-self-pilot"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:873"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A large shared prefix in the first user message does not cache across `claude -p` processes.** Two identical Opus 5.5 calls carrying a 30k-token memory block ahead of the task: the second read 1,340 cached tokens and wrote the other ~30k again, about $0.25 per call. Per-session context sits between the system prompt and the first user message, so only the system prompt and CLI preamble share a prefix. Within one session (`--resume`) caching works. Putting the shared block in `--system-prompt` probably caches, but this is untested; measure two calls before launching volume. (`memory-trap-self-pilot/cli.py`)
