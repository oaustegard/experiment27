+++
id = "embedding-inversion--nohup-driver-does-not-survive-container-restart"
kind = "gotcha"
title = "A `nohup` driver does not survive the container restart that the next user message can trigger — about a minute after the turn ends, every background process is gone"
source = "2026:embedding-inversion"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1494"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A `nohup` driver does not survive the container restart that the next user
  message can trigger — about a minute after the turn ends, every background
  process is gone.** The `embedding-inversion` driver died at step 50 of its first
  epoch when Oskar's "Status check?" resumed the session. What kept the next 7 h
  alive: a harness-tracked `Monitor` tailing the driver's log (the container
  stays up while one is armed; re-arm every 30 min because `persistent: true`
  does not extend the deadline), stage sentinels so a relaunch skips finished
  work, and a `.last.pt` checkpoint with optimizer + scheduler state at every
  epoch boundary so a kill costs at most one epoch. Chain on sentinel files,
  never on PIDs. (`embedding-inversion/ERRORS.md` #3, #4, #7)
