+++
id = "general--mojo-1-1-s-std-math-log"
kind = "gotcha"
title = "Mojo 1.1's `std.math.log` is not double precision"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1897"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Mojo 1.1's `std.math.log` is not double precision.** Up to 1.1e-10
  relative error against libm (`log(10)`). Anything matching a Python
  reference to better than 1e-9 has to call libm through `external_call`.
