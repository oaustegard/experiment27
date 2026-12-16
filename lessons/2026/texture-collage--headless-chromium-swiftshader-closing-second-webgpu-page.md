+++
id = "texture-collage--headless-chromium-swiftshader-closing-second-webgpu-page"
kind = "gotcha"
title = "In headless Chromium on SwiftShader, closing a second WebGPU page loses the first page's GPU instance"
source = "2026:texture-collage"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1074"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **In headless Chromium on SwiftShader, closing a second WebGPU page loses the first page's GPU
  instance.** Every later GPU call on the first page fails with "A valid external Instance reference no
  longer exists". Check a second WebGPU page (an exported viewer, say) in its own browser, after the first
  is done. (`texture-collage/splat/run/check_page.mjs`)
