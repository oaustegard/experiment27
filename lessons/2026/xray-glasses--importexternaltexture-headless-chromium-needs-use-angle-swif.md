+++
id = "xray-glasses--importexternaltexture-headless-chromium-needs-use-angle-swif"
kind = "gotcha"
title = "`importExternalTexture` in headless Chromium needs `--use-angle=swiftshader` and `--use-vulkan=swiftshader` together"
source = "2026:xray-glasses"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1078"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`importExternalTexture` in headless Chromium needs `--use-angle=swiftshader` and
  `--use-vulkan=swiftshader` together.** With the ANGLE flag alone the import returns an invalid
  texture and the bind group fails validation; with the Vulkan flag alone, or neither, it throws
  "Failed to import texture from video". This held for every source tried: a `VideoFrame` from RGBA,
  I420 or a canvas, and a `<video>` on `--use-fake-device-for-media-stream`. With both flags, a
  `texture_external` shader runs unmodified. (`xray-glasses/test/render-gpu.js`)
