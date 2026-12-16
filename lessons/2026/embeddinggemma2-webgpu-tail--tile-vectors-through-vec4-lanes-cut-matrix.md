+++
id = "embeddinggemma2-webgpu-tail--tile-vectors-through-vec4-lanes-cut-matrix"
kind = "gotcha"
title = "Tile vectors through `vec4` lanes to cut a matrix's reads 4x with bit-identical output"
source = "2026:embeddinggemma2-webgpu-tail"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1306"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Tile vectors through `vec4` lanes to cut a matrix's reads 4x with bit-identical output.** A
  per-vector WGSL kernel (one workgroup per vector, R read in full each time) becomes one workgroup per
  4 vectors with every activation and reduction as `vec4<f32>`: each lane does the same operations in
  the same order, so codes and floats match byte for byte, and SwiftShader ran 2.9x faster. The 16 KB
  default workgroup-memory limit set the tile at 4 (12 KB activations + 4 KB reduction), and a device
  onnxruntime-web created cannot be asked for more. (`embeddinggemma2-webgpu-tail/web/tail.js` ENCODE)
