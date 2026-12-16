+++
id = "xray-glasses--mediapipe-tasks-vision-put-int8-detector-delegate"
kind = "gotcha"
title = "MediaPipe tasks-vision: put an int8 detector on `delegate: \"CPU\"`"
source = "2026:xray-glasses"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2280"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **MediaPipe tasks-vision: put an int8 detector on `delegate: "CPU"`.** EfficientDet-Lite0 int8 on
  the GPU delegate cost 3.6 s on its first detection and ~1 s per call afterwards (SwiftShader),
  against 1.1 s init and 107 ms per call on XNNPACK. Its 4.6 MB download took 0.5 s. A detector that
  runs every few frames gains nothing from the GPU. Also create independent tasks with `Promise.all`:
  serial `createFromOptions` calls add up. Real-GPU numbers unmeasured. (`xray-glasses/README.md`)
