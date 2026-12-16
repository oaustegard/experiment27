+++
id = "general--attach-deviceorientation-before-awaiting-anything-start-hand"
kind = "gotcha"
title = "Attach `deviceorientation` before awaiting anything in the start handler"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:948"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Attach `deviceorientation` before awaiting anything in the start handler.** Headless Chromium exposes
  `DeviceOrientationEvent.requestPermission`, and the promise it returns never settles. `requestFullscreen`,
  `screen.orientation.lock` and `wakeLock.request` can hang the same way. A start handler that awaited any of them
  before `addEventListener` got zero events, and nothing reported an error. Call `requestPermission` (iOS needs it inside the tap),
  attach the listener unconditionally, and do not await the rest. Synthetic `Object.assign(new Event("deviceorientation"),
  {beta, gamma})` events then drive the page in tests. (oaustegard.github.io `games/tilt-rally/index.html`)
