+++
id = "trm-doom--webgpu-s-65-535-workgroups-per-dimension"
kind = "gotcha"
title = "WebGPU's 65,535 workgroups per dimension fails silently inside a queue of dispatches"
source = "2026:trm-doom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:958"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **WebGPU's 65,535 workgroups per dimension fails silently inside a queue of dispatches.** A 1-D elementwise dispatch
  over L·HID/64 workgroups passed the limit only on large grids; the dispatch failed validation and the pass produced
  nothing, so every whole-level TRM plan came back empty with no error surfaced to the job. Dispatch elementwise kernels
  in 2-D (x ≤ 16384) and check a large-size run against a reference, not only the training size. (`trm-doom/web/trm.js`)
