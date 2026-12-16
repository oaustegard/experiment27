+++
id = "force-touch--iphone-browser-has-no-touch-pressure-only"
kind = "gotcha"
title = "An iPhone browser has no touch pressure, only quantised contact size, and that follows posture"
source = "2026:force-touch"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:942"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **An iPhone browser has no touch pressure, only quantised contact size, and that follows posture.** Chrome on
  iOS 27.2 (WebKit) gave `PointerEvent.pressure` and `Touch.force` as 0 on every press. `radiusX`/`radiusY` came in
  steps of 12.139 px (three levels across light to firm) and `width`/`height` in steps of twice that. In one posture,
  radius separated light from firm, but a firm fingertip read smaller than a light flat thumb. Treat contact size as
  "how flat is the thumb" and design analog touch controls by position or hold time instead.
  (`force-touch/RESULTS.md`)
