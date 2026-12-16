+++
id = "image-to-wgsl--wgsl-loop-bound-read-from-storage-buffer"
kind = "gotcha"
title = "A WGSL loop bound read from a storage buffer is non-uniform, so a `workgroupBarrier()` inside the loop fails to compile"
source = "2026:image-to-wgsl"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1133"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A WGSL loop bound read from a storage buffer is non-uniform, so a `workgroupBarrier()` inside the loop
  fails to compile.** The fix is to have one invocation copy the bound into a `var<workgroup>` and every
  invocation read it back with `workgroupUniformLoad(&v)`, which the uniformity analysis treats as
  uniform. In `image-to-wgsl/web/gputrain.js` each tile's list range comes from a prefix sum in a
  storage buffer, and the forward and backward passes loop over it in batches with a barrier per batch.
