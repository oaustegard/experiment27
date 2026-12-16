+++
id = "embeddinggemma2-webgpu-tail--remex-searchbatch-not-adc-scan"
kind = "gotcha"
title = "remex `search_batch` is not an ADC scan"
source = "2026:embeddinggemma2-webgpu-tail"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1369"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **remex `search_batch` is not an ADC scan.** It scores against a cached dequantized float matrix
  (100k x 768 fp32, ~300 MB) and ran 20 queries over 100k in 43 ms; the codes-only `search_adc` took
  7.5 s for the same work. Compare a codes-only implementation (a GPU scan, a WASM scan) with
  `search_adc`, and say which one you used. (`embeddinggemma2-webgpu-tail/run/native_bench.py`)
