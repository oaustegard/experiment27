+++
id = "general--matmulnbits-only-touches-matmul-nodes"
kind = "gotcha"
title = "`MatMulNBits` only touches MatMul nodes"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3334"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **`MatMulNBits` only touches MatMul nodes**, so a large vocab embedding table
  stays fp32 and naive int4 (465MB) ends up *larger* than whole-graph int8
  (212MB). Apply `MatMulNBitsQuantizer` first, then `quantize_dynamic` to mop up.
