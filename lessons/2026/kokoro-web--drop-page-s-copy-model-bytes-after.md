+++
id = "kokoro-web--drop-page-s-copy-model-bytes-after"
kind = "gotcha"
title = "Drop the page's copy of the model bytes after `InferenceSession.create`"
source = "2026:kokoro-web"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:772"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Drop the page's copy of the model bytes after `InferenceSession.create`.** onnxruntime-web copies them into wasm
  memory; keeping the JS buffer cost 117 MB resident on a 102 MB model. wasm memory never shrinks, so the load-time
  high-water mark stays resident. (`kokoro-web` Finding 4)
