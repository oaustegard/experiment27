+++
id = "lowbit-scan-crossover--lowbit-scan-crossover-hamkern-c-remax-src"
kind = "method"
title = "- `lowbit-scan-crossover/hamkern.c` ↔ `remax/src/remax/_native.py` — an independent reimplementation of a C `__builtin_popcountll` Hamming scan that **already e"
source = "2026:lowbit-scan-crossover"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5051"
section = "Duplication map"
tags = []
supersedes = []
+++
- `lowbit-scan-crossover/hamkern.c` ↔ `remax/src/remax/_native.py` — an
  independent reimplementation of a C `__builtin_popcountll` Hamming scan that
  **already existed in `remax`**, is already dispatched to by
  `remax.packing.hamming_distances`, and whose docstring already measured
  25-35x over the NumPy path with the same 100k-1M cache falloff. Written
  because the mandated account-wide `xr` check was skipped. **Keep
  `hamkern.c`** as a standalone roofline reference (no ctypes cache, no
  fallback, so it isolates kernel cost) but treat `_native.py` as the
  implementation. Fourth documented rediscovery in this repo, and the least
  excusable: run afterwards, `xr "hamming distance popcount kernel in C over
  packed binary codes"` returns `remax/src/remax/packing.py` at rank 1 and
  `remax/src/remax/_native.py` at rank 8; `-r remax` puts `_native.py` at rank
  2 and `tests/test_native.py` at rank 4. The tool works and answers in 175 ms
  warm. It was skipped, then — when a first attempt raised
  `ModuleNotFoundError: remex` — written up as "unavailable in this container"
  rather than fixed with the `pip install` below. **An ImportError in a
  mandated check is a missing dependency, not a broken check; install it and
  re-run before concluding anything about the tool.**
  `mcp__github__search_code` with `user:oaustegard <terms>` is the no-local-
  index fallback and found `_native.py` in one query.
