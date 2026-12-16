+++
id = "pulse-video--colour-signal-from-web-camera-project-out"
kind = "gotcha"
title = "A colour signal from a web camera: project out auto-exposure, and measure it with a region that has no signal"
source = "2026:pulse-video"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1091"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A colour signal from a web camera: project out auto-exposure, and measure it with a region that has
  no signal.** Pages get no exposure control, and the camera's gain steps by a few percent every few
  seconds. On synthetic face video with a 0.4% pulse, that drift moved the green-channel heart-rate peak by
  up to 18 bpm, while POS (Wang et al. 2017), which projects out any change that scales R, G and B alike,
  stayed within 1.5 bpm. A background rectangle with no skin is a direct drift meter: the face's band-passed
  green correlated with it at 0.85-0.95 under drift and 0.11 without. Gate the output on spectral SNR. With no
  pulse the peak landed anywhere from 48 to 180 bpm at -2 to -10 dB, and a median over those windows
  happened to read 72. On one real face at a laptop, with steady exposure, the green signal was the stronger one
  (median SNR 4.7 dB against POS's 1.0, agreeing to 0.85 bpm), so do not assume POS wins where drift is small.
  Movement puts its own rhythm in: jumping jacks read about 85 per minute in the background and the face alike;
  gate on the face's brightness range minus the background's (above 0.2 in a 10 s window meant moving; a phone's
  auto-exposure alone moved the face 32%, so the face's range by itself is not a motion signal). (`pulse-video/RESULTS.md` findings 3-7)
