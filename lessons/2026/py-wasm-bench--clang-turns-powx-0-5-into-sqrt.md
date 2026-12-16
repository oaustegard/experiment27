+++
id = "py-wasm-bench--clang-turns-powx-0-5-into-sqrt"
kind = "gotcha"
title = "clang turns `pow(x, 0.5)` into `sqrt` without `-ffast-math`"
source = "2026:py-wasm-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1384"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **clang turns `pow(x, 0.5)` into `sqrt` without `-ffast-math`.** A C port of Python code that
  writes `** 0.5` then differs in the last bits and runs faster than the code it models (nbody: 5e-14,
  about 3x). `-fno-builtin-pow` keeps the libm call. (`py-wasm-bench/arms/c-ceiling/NOTES.md`)
