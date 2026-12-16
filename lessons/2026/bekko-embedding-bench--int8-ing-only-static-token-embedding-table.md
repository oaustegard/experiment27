+++
id = "bekko-embedding-bench--int8-ing-only-static-token-embedding-table"
kind = "gotcha"
title = "int8-ing only the static token-embedding table is ~free, and that is a vocab-size fact, not a quantization insight"
source = "2026:bekko-embedding-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3302"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **int8-ing only the static token-embedding table is ~free, and that is a
  vocab-size fact, not a quantization insight.** bekko's vocab is 256,000 x 384
  = a 98 M-param table that is essentially the entire 404 MiB fp32 export;
  int8ing it alone gives 404.3 -> 124.1 MiB at per-doc cosine **0.99989** to
  its own fp32, holding on both a prose and a code distribution. Mirror image
  of the `MatMulNBits` gotcha above: there the table stayed fp32 and *inflated*
  naive int4. Check where a model's parameters actually live before choosing a
  quantization recipe. (`bekko-embedding-bench/RESULTS.md`)
