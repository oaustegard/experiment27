+++
id = "eg2-wgsl-engine--weights-over-128-mib-bind-windows-one"
kind = "gotcha"
title = "Weights over 128 MiB: bind windows of one buffer, and undo the exporter's folds"
source = "2026:eg2-wgsl-engine"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1296"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Weights over 128 MiB: bind windows of one buffer, and undo the exporter's folds.** WebGPU's
  default `maxStorageBufferBindingSize` is 128 MiB, but `maxBufferSize` is 256 MiB. The full
  EmbeddingGemma 2 q4 file (174 MB) therefore fits in one buffer. Each dispatch binds
  `{offset, size}` around its own tensors, with the offset aligned to
  `minStorageBufferOffsetAlignment`, and passes word offsets relative to that window. This needs no
  repacking and no raised device limits, so a device shared with other work still runs it.
  onnx-community's exports also fold constants into neighbouring ops. A layer scalar becomes the next
  RMSNorm's epsilon, through rms(s·x, ε) = rms(x, ε/s²); the last layer's scalar has no tensor at
  all. A per-layer-input scale goes into its norm's epsilon in the same way. An engine that reads
  the weights has to read epsilons per node, not one config eps. (`eg2-wgsl-engine/run/manifest_full.py`)
