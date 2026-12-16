+++
id = "general--game-loop-that-caps-time-per-frame"
kind = "gotcha"
title = "A game loop that caps time per frame runs slower than real time on SwiftShader, so wait on game state"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:907"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A game loop that caps time per frame runs slower than real time on SwiftShader, so wait on game state.**
  A WebGPU game drew 8.5 frames a second in headless Chromium on SwiftShader and capped each frame at 0.05 s of
  game time, so its 1.7 s respawn delay took about 4 s of wall clock and a 4 s `waitForTimeout` read it as stuck.
  Poll the page's own state (`waitForFunction(() => game.state === 'play')`) instead. (oaustegard.github.io `games/tiltgrid/tests/check.mjs`)
