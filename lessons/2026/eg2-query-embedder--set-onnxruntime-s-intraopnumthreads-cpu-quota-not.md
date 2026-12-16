+++
id = "eg2-query-embedder--set-onnxruntime-s-intraopnumthreads-cpu-quota-not"
kind = "gotcha"
title = "Set onnxruntime's `intraOpNumThreads` to the CPU quota, not the visible cores"
source = "2026:eg2-query-embedder"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2362"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Set onnxruntime's `intraOpNumThreads` to the CPU quota, not the visible cores.** Inside a
  container limited to 1 vCPU on a 4-core host, the default four threads made a short EG2 query take
  203 ms; one thread, 110 ms. At half a vCPU, 494 vs 207 ms. Cloud container platforms (Cloudflare
  Containers, Cloud Run, Fargate) all impose CPU by quota. (`eg2-query-embedder/RESULTS.md`)
