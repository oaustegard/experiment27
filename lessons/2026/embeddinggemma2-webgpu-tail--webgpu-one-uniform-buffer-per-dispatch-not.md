+++
id = "embeddinggemma2-webgpu-tail--webgpu-one-uniform-buffer-per-dispatch-not"
kind = "gotcha"
title = "WebGPU: one uniform buffer per dispatch, not `queue.writeBuffer` into a shared one"
source = "2026:embeddinggemma2-webgpu-tail"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1194"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **WebGPU: one uniform buffer per dispatch, not `queue.writeBuffer` into a shared one.** A
  `writeBuffer` lands before the whole submit, so several dispatches recorded into one command
  encoder all see the last value written. Create each uniform `mappedAtCreation` and destroy it right
  after the submit; destruction waits for the submitted work. (`embeddinggemma2-webgpu-tail/web/tail.js`)
