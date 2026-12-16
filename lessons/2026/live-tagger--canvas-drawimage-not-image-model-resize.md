+++
id = "live-tagger--canvas-drawimage-not-image-model-resize"
kind = "gotcha"
title = "Canvas `drawImage` is not an image-model resize"
source = "2026:live-tagger"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2265"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Canvas `drawImage` is not an image-model resize.** Chromium's 2D canvas downscales
  without a low-pass filter (SwiftShader ignores `imageSmoothingQuality = "high"`), so a
  480 px crop drawn to 256 px matches naive bilinear sampling, not PIL's antialiased resize
  that model preprocessors use: MobileCLIP-S0 embeddings fell to cosine 0.975-0.996 against
  onnxruntime on the PIL pipeline and the top 5 tags changed on 4 of 6 images. Draw the crop
  1:1, resample in JS with PIL's separable triangle filter, and crop at integer offsets
  (`Math.floor((w - s) / 2)`, as PIL does; a half-pixel shift alone cost 0.002). Result
  0.99994+. Check any browser preprocessing against the Python pipeline before blaming the
  model backend. (`live-tagger/web/app.js` `pixels()`, `live-tagger/RESULTS.md`)
