+++
id = "xray-glasses--camera-into-webgpu-copy-through-2d-canvas"
kind = "gotcha"
title = "Camera into WebGPU: copy through a 2D canvas, not `importExternalTexture`, if phones matter"
source = "2026:xray-glasses"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1084"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Camera into WebGPU: copy through a 2D canvas, not `importExternalTexture`, if phones matter.** On
  iOS 26 WebKit's `importExternalTexture(video)` gets the sensor frame without its rotation, so a
  portrait camera shows 90 degrees off, while MediaPipe and canvas `drawImage` see it upright
  (tfjs#8733 reports the same). `drawImage(video)` into an OffscreenCanvas (cap it near 640 px), then
  `copyExternalImageToTexture` into an rgba8unorm texture (usage needs RENDER_ATTACHMENT), fixed it;
  confirmed upright on an iPhone. `textureSampleBaseClampToEdge` takes a `texture_2d<f32>` too, so the shader barely
  changes. (`xray-glasses/web/index.html` `frameTexture`)
