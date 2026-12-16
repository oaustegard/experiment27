+++
id = "bekko-embedding-bench--model-card-s-openvino-vs-onnx-runtime"
kind = "gotcha"
title = "A model card's OpenVINO-vs-ONNX-Runtime speedup does not survive a small-core box"
source = "2026:bekko-embedding-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1693"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A model card's OpenVINO-vs-ONNX-Runtime speedup does not survive a
  small-core box.** bekko-embedding-v1's card claims ORT is 5.5x slower than
  OpenVINO on x86 CPU; measured on 4 vCPU they are within 8% (20.1 vs 21.8
  chunks/s). Report `nproc` with any throughput number, and do not pick a
  runtime on a card's benchmark without re-measuring on your own core count.
  (`bekko-embedding-bench`)
