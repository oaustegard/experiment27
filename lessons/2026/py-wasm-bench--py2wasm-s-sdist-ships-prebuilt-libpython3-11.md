+++
id = "py-wasm-bench--py2wasm-s-sdist-ships-prebuilt-libpython3-11"
kind = "gotcha"
title = "py2wasm's sdist ships a prebuilt `libpython3.11.a` for wasm32-wasi"
source = "2026:py-wasm-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1390"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **py2wasm's sdist ships a prebuilt `libpython3.11.a` for wasm32-wasi** (wasi-sdk 21): a
  ready link target for stock CPython-on-WASI or for statically linked C extensions. py2wasm downloads
  wasi-sdk on any invocation unless `WASI_SDK_DIR` is set. GitHub release assets download fine from
  CCotw even where `github.com` pages return 403. (`py-wasm-bench/`)
