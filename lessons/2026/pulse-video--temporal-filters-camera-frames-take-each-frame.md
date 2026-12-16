+++
id = "pulse-video--temporal-filters-camera-frames-take-each-frame"
kind = "gotcha"
title = "Temporal filters on camera frames: take each frame's own dt"
source = "2026:pulse-video"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1103"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Temporal filters on camera frames: take each frame's own dt.** Camera frames arrive late or get skipped
  when the GPU is busy. An exponential smoother with gain `1 - exp(-2*pi*f*dt)` per frame keeps its cutoff in
  hertz whatever the spacing, and a difference of two-pole smoothers makes a band-pass that needs no fixed
  rate. Use `requestVideoFrameCallback`'s `captureTime`, else `mediaTime`. (`pulse-video/web/evm.js`)
