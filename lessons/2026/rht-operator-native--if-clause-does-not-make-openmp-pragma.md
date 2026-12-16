+++
id = "rht-operator-native--if-clause-does-not-make-openmp-pragma"
kind = "gotcha"
title = "An `if (...)` clause does not make an OpenMP pragma free"
source = "2026:rht-operator-native"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4326"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **An `if (...)` clause does not make an OpenMP pragma free.** The outlined
  parallel region compiled 37% slower single-threaded than the same loop
  without the pragma; an explicit serial branch outside the region recovered
  it. (`rht-operator-native/ERRORS.md` #2)
