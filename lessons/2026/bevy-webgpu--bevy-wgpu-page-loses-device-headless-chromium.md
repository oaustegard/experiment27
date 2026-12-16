+++
id = "bevy-webgpu--bevy-wgpu-page-loses-device-headless-chromium"
kind = "gotcha"
title = "A Bevy (wgpu) page loses the device in headless Chromium even with `--use-vulkan=swiftshader`; run it headful under Xvfb"
source = "2026:bevy-webgpu"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1061"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A Bevy (wgpu) page loses the device in headless Chromium even with `--use-vulkan=swiftshader`; run it
  headful under Xvfb.** Bevy 0.20 on WebGPU logged "A valid external Instance reference no longer exists" and
  quit on `DeviceLost` before its first frame in headless mode, with every flag above. The same Chromium and
  flags with `headless: false` under `xvfb-run -a` drew every frame (about 1 fps on SwiftShader).
  (`bevy-webgpu/test/smoke.mjs`)
