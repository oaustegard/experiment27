+++
id = "aeyu-demo-reel--capturing-browser-animation-step-playwright-s-fake"
kind = "gotcha"
title = "Capturing a browser animation: step Playwright's fake clock instead of recording in real time"
source = "2026:aeyu-demo-reel"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:990"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Capturing a browser animation: step Playwright's fake clock instead of recording in real
  time.** A CDP screencast of a WebGPU canvas on SwiftShader delivered 4 fps.
  `page.clock.install()` then `page.clock.pauseAt(...)`, since `install()` alone keeps ticking at
  real speed and a slow screenshot lets the app run ahead. Then per frame `fastForward(step)`,
  `runFor(34)`, a 40 ms real wait and a screenshot give evenly spaced frames however slow the
  renderer is. Click controls by exact
  accessible name: `/play/i` matched "Make a 30 second replay video". (`aeyu-demo-reel/README.md`)
