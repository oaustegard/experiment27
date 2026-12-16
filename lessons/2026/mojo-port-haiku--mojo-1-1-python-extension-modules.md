+++
id = "mojo-port-haiku--mojo-1-1-python-extension-modules"
kind = "gotcha"
title = "Mojo 1.1 for Python extension modules"
source = "2026:mojo-port-haiku"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1887"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Mojo 1.1 for Python extension modules** (`mojo-port-haiku/`). Install
  `uv pip install --system --break-system-packages modular==26.6.0 --no-deps`
  then `mojo==1.1.0 max==26.6.0`. 1.1 broke 1.0's spellings: `Pointer` not
  `UnsafePointer`, `MutAnyOrigin` (no `MutExternalOrigin`), `p[unsafe_offset=i]`,
  and `@export def PyInit_<name>() abi("C")`. Modular's github.com/modular/skills
  (`mojo-syntax`, `mojo-python-interop`) track the current release; the
  `coding-mojo` skill's table does not. A `.so` imported as `pkg._kernel` needs
  `PyInit__kernel`. Crossing costs ~3.3 µs per call and ~1.5 µs per `str` in
  and out, more than most per-item Python work, so move data as numpy/UTF-32
  buffers (0.19 µs/word round trip) and batch the calls.
