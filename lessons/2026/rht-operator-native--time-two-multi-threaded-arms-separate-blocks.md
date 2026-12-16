+++
id = "rht-operator-native--time-two-multi-threaded-arms-separate-blocks"
kind = "gotcha"
title = "Time two multi-threaded arms in separate blocks, never interleaved"
source = "2026:rht-operator-native"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4320"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Time two multi-threaded arms in separate blocks, never interleaved.**
  OpenBLAS workers and a libgomp team both spin-wait after returning, so
  alternating dense and OpenMP cells runs each against the other's spinning
  threads. It made a 4-thread OpenMP kernel scale 0.9x at d=384 while
  `sgemm` scaled 2x; blocked timing with a 0.5 s sleep between blocks gave
  normal scaling. (`rht-operator-native/ERRORS.md` #1)
