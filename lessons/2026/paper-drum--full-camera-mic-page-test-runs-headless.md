+++
id = "paper-drum--full-camera-mic-page-test-runs-headless"
kind = "gotcha"
title = "A full camera-and-mic page test runs headless from files"
source = "2026:paper-drum"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:971"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A full camera-and-mic page test runs headless from files.** `--use-file-for-fake-video-capture=x.y4m` and
  `--use-file-for-fake-audio-capture=x.wav` (both loop) with `--use-fake-ui-for-media-stream`; a y4m is a header
  line and raw 4:2:0 frames, easy to write with numpy. A generated photo (Muninn `image`) is enough for MediaPipe
  hands to find a fingertip. The hand tracker ran at ~3 frames a second beside SwiftShader WebGPU, so loosen any
  time window that assumes camera frame rate. (`paper-drum/test/make-fixtures.py`, `e2e.mjs`)
