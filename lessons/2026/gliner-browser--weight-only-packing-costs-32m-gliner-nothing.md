+++
id = "gliner-browser--weight-only-packing-costs-32m-gliner-nothing"
kind = "negative"
title = "Weight-only packing costs a 32M GLiNER nothing; ±31 on its text layers costs 0.48 (gliner-browser)"
source = "2026:gliner-browser"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4910"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### Weight-only packing costs a 32M GLiNER nothing; ±31 on its text layers costs 0.48 (gliner-browser)

`gliner-bi-edge-v2.0` (Ettin-32m text encoder, MiniLM label encoder, span head) packed with 4-bit token tables,
int8 layers at ±63 and int8 heads scored 54.28 on the 7-set zero-shot benchmark against 54.23 in fp32, and its
files went from 241.4 to 49.5 MB (39.9 MB brotli). Quantizing one part at a time moved the score by at most 0.19,
except the text layers at ±31, which cost 0.48; the ±31 that held on the Ettin-17m decider does not carry over
here. Activations stayed in fp32. Individual predictions still move (19% of entities at 0.5 changed on 56 inputs),
so score packing on the full benchmark. (`gliner-browser/results/pack_cost_biedge.json`)
