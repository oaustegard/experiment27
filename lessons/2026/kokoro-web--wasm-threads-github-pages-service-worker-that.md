+++
id = "kokoro-web--wasm-threads-github-pages-service-worker-that"
kind = "gotcha"
title = "wasm threads on GitHub Pages: a service worker that adds COOP/COEP (`kokoro-web/web/coi.js`)"
source = "2026:kokoro-web"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:775"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **wasm threads on GitHub Pages: a service worker that adds COOP/COEP (`kokoro-web/web/coi.js`).** Without isolation
  onnxruntime-web runs one thread, 2.8× slower for Kokoro. Every cross-origin fetch must use CORS under `require-corp`.
