+++
id = "room-drum--two-webgpu-readbacks-flight-need-two-staging"
kind = "gotcha"
title = "Two WebGPU readbacks in flight need two staging buffers"
source = "2026:room-drum"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1219"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Two WebGPU readbacks in flight need two staging buffers.** A second `mapAsync` on a buffer
  whose first map is still pending throws "Buffer already has an outstanding map pending". Keep a
  pool and return each buffer after `unmap`. And stop the producer on the first error: a render loop
  whose `finally` re-pumps turns that throw into a tight loop that hangs the tab.
  (`room-drum/web/engine.js` `render`)
