+++
id = "xray-glasses--facing-camera-away-use-nose-s-world"
kind = "gotcha"
title = "Facing the camera or away: use the nose's world depth, not visibility"
source = "2026:xray-glasses"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2285"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Facing the camera or away: use the nose's world depth, not visibility.** MediaPipe Pose (lite) gives
  nose, eye and ear visibility of 0.99-1.0 on people seen from behind. Its world landmarks do know:
  nose z minus mean shoulder z was <= -0.034 m on 20/20 front views and >= +0.12 m on 6 of 7 detected
  back views. The miss was two people side by side. The shoulders also swap image sides from behind
  (19/20, 6/7), so left/right labels stay anatomically right. Face Landmarker finding a face confirms
  front but misses most faces under ~60 px. (`xray-glasses/test/facing-signals.py`)
