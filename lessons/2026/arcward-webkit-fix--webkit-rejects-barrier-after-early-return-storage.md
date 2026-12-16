+++
id = "arcward-webkit-fix--webkit-rejects-barrier-after-early-return-storage"
kind = "negative"
title = "WebKit rejects a barrier after an early return on a storage texture's size (arcward-webkit-fix)"
source = "2026:arcward-webkit-fix"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4944"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### WebKit rejects a barrier after an early return on a storage texture's size (arcward-webkit-fix)

WebKit's WGSL compiler (Safari, and every iOS browser) treats `textureDimensions()` of a `texture_storage_*` as
non-uniform, so `if (wg.x >= textureDimensions(out).x) { return; }` followed by `workgroupBarrier()` fails there with
"call to 'workgroupBarrier' requires uniform control flow", while Tint and naga accept it, as the spec says they
should. `workgroup_id`, uniform-buffer values and a sampled texture's size are uniform on WebKit. Guard the store
instead of returning (or delete a return that cannot fire), or compare against a size passed in a uniform; both
compiled on the phone. Checked on iOS 27.2.1 (Chrome iOS 158); a
shader that passes SwiftShader (Chrome's software GPU), Chrome and naga can still fail here, so compile WGSL on a WebKit device before
calling it portable. Replaying a recorded trace of every `create*` call on the phone through the GPU bridge (`gpu-bridge/`) finds such failures
in about a minute (`arcward-webkit-fix/tools/`).
