+++
id = "embeddinggemma2-webgpu-tail--onnxruntime-web-outputs-that-stay-gpu-preferredoutputlocatio"
kind = "gotcha"
title = "onnxruntime-web outputs that stay on the GPU: `preferredOutputLocation` plus ORT's own device"
source = "2026:embeddinggemma2-webgpu-tail"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1043"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **onnxruntime-web outputs that stay on the GPU: `preferredOutputLocation` plus ORT's own device.**
  `InferenceSession.create(url, { executionProviders: ['webgpu'], preferredOutputLocation:
  { name: 'gpu-buffer' } })` returns tensors whose `.gpuBuffer` is a live `GPUBuffer`; `await
  ort.env.webgpu.device` (after the session exists) is the `GPUDevice` that owns it, and your own
  pipelines on that device can bind it directly. Zero `getData` calls on the encode path; dispose the
  tensors only after `queue.onSubmittedWorkDone()`. (`embeddinggemma2-webgpu-tail/interop/`)
