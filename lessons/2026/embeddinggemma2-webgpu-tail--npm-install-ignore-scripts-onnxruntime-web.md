+++
id = "embeddinggemma2-webgpu-tail--npm-install-ignore-scripts-onnxruntime-web"
kind = "gotcha"
title = "`npm install --ignore-scripts` for onnxruntime-web"
source = "2026:embeddinggemma2-webgpu-tail"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1264"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`npm install --ignore-scripts` for onnxruntime-web.** `@huggingface/transformers` pulls
  onnxruntime-node, whose postinstall downloads native binaries the sandbox blocks; the browser builds
  need no install script. (`embeddinggemma2-webgpu-tail/interop/package.json`)
