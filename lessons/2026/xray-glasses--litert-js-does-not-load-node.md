+++
id = "xray-glasses--litert-js-does-not-load-node"
kind = "gotcha"
title = "LiteRT.js does not load in Node"
source = "2026:xray-glasses"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1179"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **LiteRT.js does not load in Node.** `loadLiteRt` injects a `<script>` tag (`document is not
  defined`). To check a LiteRT.js result headless, serve `node_modules` over localhost with an import
  map for `@litertjs/core` and `@litertjs/wasm-utils` and run it in Playwright's Chromium; the wasm
  accelerator needs no GPU flags. (`xray-glasses/README.md`, Verification)
