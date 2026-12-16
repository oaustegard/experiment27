+++
id = "bevy-webgpu--ubuntu-s-binaryen-package-wasm-opt-v108"
kind = "gotcha"
title = "Ubuntu's `binaryen` package (wasm-opt v108) breaks wasm-bindgen output"
source = "2026:bevy-webgpu"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1066"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Ubuntu's `binaryen` package (wasm-opt v108) breaks wasm-bindgen output.** After `wasm-opt -Os` the page
  threw `WebAssembly.Table.set(): Argument 1 is invalid for table` in `__wbindgen_init_externref_table`.
  Binaryen v132 from npm (`npm i binaryen`, `node_modules/.bin/wasm-opt`) works and halves a Bevy module
  (47.3 to 21.7 MB). (`bevy-webgpu/build.sh`)
