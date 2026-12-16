+++
id = "embeddinggemma2-webgpu-tail--wgsl-rejects-non-finite-constants-including-ones"
kind = "gotcha"
title = "WGSL rejects non-finite constants, including ones made with `bitcast`"
source = "2026:embeddinggemma2-webgpu-tail"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1279"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **WGSL rejects non-finite constants, including ones made with `bitcast`.** A const-evaluated
  `bitcast<f32>(0xff800000u)` is -inf and fails shader creation ("cannot be represented as 'f32'"),
  and so does a `-3.40282347e38` literal. Use `bitcast<f32>(0xff7fffffu)` (-FLT_MAX) as a sort
  sentinel, with an index that loses every tie. (`embeddinggemma2-webgpu-tail/web/tail.js` TOPK)
