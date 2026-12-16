+++
id = "trm-doom--lockstep-game-harness-must-read-state-often"
kind = "gotcha"
title = "A lockstep game harness must read state as often as the agent acts"
source = "2026:trm-doom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:962"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A lockstep game harness must read state as often as the agent acts.** Reading DOOM's state every second tic while
  the bot steered every tic applied each turn twice from a stale angle; aim never settled and the bot faced walls in
  fights. (`trm-doom/web/runner.js`)
