+++
id = "texture-collage--swiftshader-s-gpu-process-dies-very-large"
kind = "gotcha"
title = "SwiftShader's GPU process dies on a very large WGSL shader"
source = "2026:texture-collage"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1070"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **SwiftShader's GPU process dies on a very large WGSL shader.** A 540 kB shader of 10 functions over
  30 const arrays (512 vec4s each) lost the device about 12 s into compiling; 230 kB (4 functions) drew
  after 35 s. The same 800 kB shader compiled in 0.23 s on an Apple GPU. Test the code path on SwiftShader
  with a cut-down instance and the full size on real hardware. (`texture-collage/splat/run/check_page.mjs`)
