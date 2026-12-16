+++
id = "general--simd-instruction-you-assume-load-bearing-usually"
kind = "gotcha"
title = "A SIMD instruction you assume is load-bearing usually is not — rebuild at a lower `-march` and measure before scoping a result to it"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4174"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **A SIMD instruction you assume is load-bearing usually is not — rebuild at a
  lower `-march` and measure before scoping a result to it.** The obvious
  explanation for a slow popcount scan on one container was a missing AVX-512
  VPOPCNTDQ. Rebuilding the same C source at `-march=x86-64-v3` and `v2`
  (objdump confirming **zero** `vpopcnt` instructions — gcc emits a
  table/Harley-Seal popcount, per Muła/Kurz/Lemire) cost **6%**: 34.7x and
  34.8x over BLAS against 37.0x. Cheap to run, and it kills an entire class of
  "their hardware was different" hand-waving. Practical consequence:
  `remax/_native.py` compiles at import with plain `-O3` and **no `-march`**,
  which is the right call for a cached user-side compile — that portability is
  worth ~6%, now measured rather than assumed.
