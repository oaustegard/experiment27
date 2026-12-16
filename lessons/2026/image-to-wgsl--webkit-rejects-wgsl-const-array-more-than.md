+++
id = "image-to-wgsl--webkit-rejects-wgsl-const-array-more-than"
kind = "gotcha"
title = "WebKit rejects a WGSL `const` array of more than 2,047 elements; Chromium accepts larger ones"
source = "2026:image-to-wgsl"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1144"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **WebKit rejects a WGSL `const` array of more than 2,047 elements; Chromium accepts larger ones.**
  Every browser on iOS uses WebKit, so a shader that compiles in Chromium, naga and SwiftShader can
  fail on an iPhone with "constant array cannot have more than 2047 elements". (Chromium's own
  limit is different: an array constructor may hold at most 32,767 elements.) A shader that carries
  its data in one `const` array of `u32` therefore holds at most 2,047 words. Two layouts get past
  the limit and compile: four words per `vec4u` element, or the words split across several arrays.
  In image-to-wgsl, a shader of 1,922 words ran 1.36 times slower on an iPhone as `vec4u`, and 2.32
  times slower as four arrays, than as one plain array. At 7,682 words both layouts failed on the
  iPhone: one render did not finish within minutes and the other lost the GPU device. Moving the data
  to a storage buffer or a texture is the obvious next step, but it is untested.
  (`image-to-wgsl/RESULTS.md` finding 6)
