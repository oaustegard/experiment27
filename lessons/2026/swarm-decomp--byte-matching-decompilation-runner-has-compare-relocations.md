+++
id = "swarm-decomp--byte-matching-decompilation-runner-has-compare-relocations"
kind = "gotcha"
title = "A byte-matching decompilation runner has to compare relocations by target, and has to be validated on the original source"
source = "2026:swarm-decomp"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3919"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **A byte-matching decompilation runner has to compare relocations by target, and has to be
  validated on the original source.** Compile with `-ffunction-sections -fdata-sections` so every
  function and variable has its own section, zero the relocation fields, and compare each
  relocation by what it points at (named symbol, string contents, constant bytes, variable name),
  never by address; otherwise a reordered string literal fails a correct function. Then feed the
  original source through the same TU generator: swarm-decomp matched 2,699/2,699 at `-O0` and
  1,768/1,768 at `-O2`, and `-O1` source against `-O2` targets matched 139/1,768 as a negative
  control. (`swarm-decomp/tests/lib/objcmp.py`, `swarm-decomp/README.md` Method)
