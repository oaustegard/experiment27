+++
id = "py-wasm-bench--mypyc-cross-compiled-wasm32-reads-pointer-size"
kind = "gotcha"
title = "mypyc cross-compiled to wasm32 reads pointer size from the build host"
source = "2026:py-wasm-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1387"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **mypyc cross-compiled to wasm32 reads pointer size from the build host.** List literals get
  8-byte strides and silently hold garbage floats. Pin `sysconfig` `SIZEOF_SIZE_T=4` before mypyc is
  imported. (`py-wasm-bench/arms/mypyc-wasi/gen_c.py`)
