+++
id = "bevy-webgpu--webkit-rejects-texture-sampler-bound-let-bevy"
kind = "negative"
title = "WebKit rejects a texture or sampler bound to a `let`; Bevy 0.20's PBR shader does it (bevy-webgpu)"
source = "2026:bevy-webgpu"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4956"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### WebKit rejects a texture or sampler bound to a `let`; Bevy 0.20's PBR shader does it (bevy-webgpu)

`let texture = pbr_bindings::base_color_texture;` is valid to Chromium's Tint and fails in WebKit (Safari and
every iOS browser, checked in Chrome on iOS 27.2.1) with "'texture_2d<f32>' cannot be used as the type of a
'let'". Bevy 0.20's `pbr_fragment.wesl` does this 8 times in the StandardMaterial fragment shader as Bevy assembles it
at run time, so a Bevy 3D scene using StandardMaterial stops on iOS with only "Fragment module is invalid" (Bevy's prepass
shaders have the same pattern; this scene does not use them). `bevy-webgpu/web/wgsl-compat.js`, a script the page loads
before the engine, wraps `GPUDevice.prototype.createShaderModule`: it deletes each such `let` and puts the global's
name in its place for the rest of the block. With it the Glow Garden scene renders on an iPhone (Chrome, iOS 27.2.1) at 50 to 67 fps. The rewrite runs in
every browser and on any WGSL, and a later `let` of the same name in an inner block is left alone. Any WGSL meant for
WebKit should pass texture and sampler globals directly or as function parameters. wgpu reports only that
a module is invalid; the browser's message and line come from the module's `getCompilationInfo()`, which
`bevy-webgpu/web/gpu-diag.js` logs with the surrounding source lines.
