+++
id = "browser-decider--wgsl-kernel-that-never-reads-declared-binding"
kind = "gotcha"
title = "A WGSL kernel that never reads a declared binding makes its bind group invalid, and the pass then runs nothing"
source = "2026:browser-decider"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1981"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A WGSL kernel that never reads a declared binding makes its bind group invalid, and the pass then runs nothing.**
  With `layout: "auto"`, bindings the shader does not use are left out of the layout, so a bind group that supplies them
  fails validation; every later dispatch in the command buffer is dropped and the readback holds stale or zero data, with
  no exception. `browser-decider`'s gather kernel skipped the `dn` uniform: logits were garbage and SwiftShader "timed"
  1,700 tokens at 6 ms. Read every binding (a no-op comparison is enough), and push an error scope around the first run
  of a new engine. (`attentionLong` in `_lib/wgsl/kernels.js`, from browser-decider; RESULTS Log)
