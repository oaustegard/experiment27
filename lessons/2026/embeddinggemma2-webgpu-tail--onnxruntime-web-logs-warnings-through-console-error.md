+++
id = "embeddinggemma2-webgpu-tail--onnxruntime-web-logs-warnings-through-console-error"
kind = "gotcha"
title = "onnxruntime-web logs warnings through `console.error`"
source = "2026:embeddinggemma2-webgpu-tail"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1373"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **onnxruntime-web logs warnings through `console.error`.** The EG2 q4 graph prints two
  `VerifyEachNodeIsAssignedToAnEp` warnings at session creation, which fail any zero-console-errors
  check. They come from the native logger: `ort.env.logLevel = 'error'` does not silence them (tried);
  the session option `logSeverityLevel: 3` in `InferenceSession.create` does. (`embeddinggemma2-webgpu-tail/web/demo.js`)
