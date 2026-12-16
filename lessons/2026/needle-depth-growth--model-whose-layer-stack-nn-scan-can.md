+++
id = "needle-depth-growth--model-whose-layer-stack-nn-scan-can"
kind = "gotcha"
title = "A model whose layer stack is an `nn.scan` can be grown to arbitrary depth by concatenating along one axis — check for a scanned stack before assuming depth is fixed at export"
source = "2026:needle-depth-growth"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2636"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A model whose layer stack is an `nn.scan` can be grown to arbitrary depth
  by concatenating along one axis — check for a scanned stack before assuming
  depth is fixed at export.** In Cactus Needle 2 every per-layer tensor carries a
  leading `num_layers` axis (block weights inside the scanned collection, MHC
  lane parameters as explicit `(L, ...)` arrays) and nothing downstream hardcodes
  the count, so growth is `np.concatenate` plus a config bump. Verified
  byte-identical (`max |delta| = 0.0`) at 27 -> 31 and 27 -> 48 layers with
  identity-initialised blocks. The identity recipe is worth stealing for any
  gated-residual architecture: drive the residual gate's pre-sigmoid parameter to
  a value that underflows (a zero-init gate is `sigmoid(0) = 0.5`, **not**
  identity — the most common way to get this wrong), zero the second branch's
  output scale, and set any learned mixing matrix to a logit scale large enough
  that its normaliser returns the identity. Note an init that is *called*
  identity may not be one: this checkpoint's `_res_identity_init` is `4.0 * I`,
  which Sinkhorn maps to ~1.8% off-diagonal mass; 40 is needed for an actual
  identity. (`needle-depth-growth/README.md`)
