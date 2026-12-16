+++
id = "eg2-query-embedder--node-any-runtime-pid-1-container-ignores"
kind = "gotcha"
title = "Node (or any runtime) as PID 1 in a container ignores SIGTERM unless it installs a handler"
source = "2026:eg2-query-embedder"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1019"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Node (or any runtime) as PID 1 in a container ignores SIGTERM unless it installs a handler.**
  The kernel gives PID 1 no default signal actions, so `docker stop`, a platform's idle shutdown
  (Cloudflare Containers' `sleepAfter`, the Container class's `stop()`) and rollouts all fall
  through to SIGKILL, or, where the platform never escalates, leave the container running and
  billing indefinitely. Add `process.on('SIGTERM', () => process.exit(0))`, or run under
  `tini`/`docker run --init`. Test with `docker stop -t 8`: exit code 137 after the full timeout
  means the signal was ignored. (`eg2-query-embedder/RESULTS.md`, finding 8)
