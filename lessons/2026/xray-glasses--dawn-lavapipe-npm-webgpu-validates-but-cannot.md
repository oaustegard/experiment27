+++
id = "xray-glasses--dawn-lavapipe-npm-webgpu-validates-but-cannot"
kind = "gotcha"
title = "Dawn on lavapipe (npm `webgpu`) validates but cannot draw in these containers"
source = "2026:xray-glasses"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1107"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Dawn on lavapipe (npm `webgpu`) validates but cannot draw in these containers.** Shader
  compilation, `getCompilationInfo` and pipeline creation work, so it is a good WGSL checker. Copy
  work completes (a `writeBuffer` maps back), but the first draw kills the process: a one-triangle
  pass segfaults, and a heavier one aborts with "The futex facility returned an unexpected error
  code", in the claude.ai sandbox (gVisor) and in the Claude Code Firecracker VM alike.
  `LP_NUM_THREADS=0` does not help. To execute shaders, use headless Chromium on SwiftShader.
  (`xray-glasses/test/wgsl-check.js`, `README.md`)
