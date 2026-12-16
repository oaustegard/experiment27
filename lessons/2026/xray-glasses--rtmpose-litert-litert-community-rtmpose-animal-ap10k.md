+++
id = "xray-glasses--rtmpose-litert-litert-community-rtmpose-animal-ap10k"
kind = "gotcha"
title = "RTMPose LiteRT (`litert-community/RTMPose-Animal-AP10K-LiteRT`): `output_0` is simcc_x, split ratio 2"
source = "2026:xray-glasses"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2274"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **RTMPose LiteRT (`litert-community/RTMPose-Animal-AP10K-LiteRT`): `output_0` is simcc_x,
  split ratio 2.** Two `[1, 17, 512]` outputs for a 256 px input; decode as `argmax / 2` in crop
  pixels. Swapped order puts AP-10K keypoints 160-430 px off; ratios 1.5 or 2.5 put them 93-325 px
  off. LiteRT.js 2.5.3 returns `outs` in the same order as Python's signature runner. Peak values are
  raw SimCC maxima of about 0.9-1.5, not probabilities. Input is NCHW float, ImageNet mean/std on
  0-255 RGB. (`xray-glasses/test/verify-rtmpose.js`)
