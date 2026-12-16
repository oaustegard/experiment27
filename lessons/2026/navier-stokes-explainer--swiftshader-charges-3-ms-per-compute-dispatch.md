+++
id = "navier-stokes-explainer--swiftshader-charges-3-ms-per-compute-dispatch"
kind = "gotcha"
title = "SwiftShader charges ~3 ms per compute dispatch regardless of size"
source = "2026:navier-stokes-explainer"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1183"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **SwiftShader charges ~3 ms per compute dispatch regardless of size.** A stable-fluids step of
  ~50 dispatches on a 320 x 108 grid took 165 ms; the same step is about 1 ms on a laptop GPU. A
  simulation that needs a thousand steps to develop (a cylinder wake) cannot be watched in real
  time headless: step it in-page in a loop with `await queue.onSubmittedWorkDone()` every few dozen
  steps, then screenshot. (`navier-stokes-explainer/run/verify.mjs` `ff`)
