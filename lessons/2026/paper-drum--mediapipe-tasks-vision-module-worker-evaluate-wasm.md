+++
id = "paper-drum--mediapipe-tasks-vision-module-worker-evaluate-wasm"
kind = "gotcha"
title = "MediaPipe tasks-vision in a module Worker: evaluate the wasm loader globally first"
source = "2026:paper-drum"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:966"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **MediaPipe tasks-vision in a module Worker: evaluate the wasm loader globally first.** tasks-vision 1.1.0's
  loader tries `importScripts`, which throws in a module Worker, falls back to `import()`, and then fails with
  "ModuleFactory not set." because the classic script's `ModuleFactory` lands in module scope. Before
  `createFromOptions`: `if (!self.ModuleFactory) (0, eval)(await (await fetch(files.wasmLoaderPath)).text())`.
  Needs a page without a CSP that blocks eval (GitHub Pages is fine). (`paper-drum/web/hands-worker.js`)
