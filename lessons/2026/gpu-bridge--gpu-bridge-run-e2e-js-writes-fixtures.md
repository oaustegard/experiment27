+++
id = "gpu-bridge--gpu-bridge-run-e2e-js-writes-fixtures"
kind = "gotcha"
title = "`gpu-bridge/run/e2e.js` writes its fixtures into the current directory"
source = "2026:gpu-bridge"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1978"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`gpu-bridge/run/e2e.js` writes its fixtures into the current directory.** Run from the repo root, it leaves
  `bare.git/`, `seed/`, `clone/`, `out/` and a dozen job files there. Run it from a scratch directory.
