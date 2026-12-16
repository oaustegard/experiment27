+++
id = "embeddinggemma2-webgpu-tail--swiftshader-timings-can-reverse-gpu-conclusion-have"
kind = "gotcha"
title = "SwiftShader timings can reverse a GPU conclusion; have a person run an instrumented page"
source = "2026:embeddinggemma2-webgpu-tail"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1188"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **SwiftShader timings can reverse a GPU conclusion; have a person run an instrumented page.** On
  SwiftShader a GPU top-k was slower than reading 2M scores back and selecting on the host (8.8 s vs
  7.0 s); on a Mac's Metal GPU it was faster (18.8 ms vs 23.5 ms), and the real model ran 250x faster.
  Ship the bench as a Pages page with a Run button and a Copy JSON button that records the adapter and
  user agent, and ask Oskar to paste a second run: minutes of his time against ~40 min per software run.
  (`embeddinggemma2-webgpu-tail/web/bench_tail.html`, `RESULTS.md` round 4)
