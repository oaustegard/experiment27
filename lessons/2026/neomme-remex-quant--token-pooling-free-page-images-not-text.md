+++
id = "neomme-remex-quant--token-pooling-free-page-images-not-text"
kind = "gotcha"
title = "Token pooling is free on page images and not on text — the same `HierarchicalTokenPooling` at factor 2 costs −0.019 nDCG@10 on 320-token SciFact abstracts and −0.004 on 2,900-patch DocVQA pages"
source = "2026:neomme-remex-quant"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3237"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Token pooling is free on page images and not on text — the same
  `HierarchicalTokenPooling` at factor 2 costs −0.019 nDCG@10 on 320-token
  SciFact abstracts and −0.004 on 2,900-patch DocVQA pages.** Scanned pages
  carry many near-duplicate patch vectors (margins, background) that Ward
  clustering merges without loss; prose tokens do not. Consequence for a
  page-image index: pool first, then quantize — pool2 + remex 1-bit is 64x
  under fp32 at −0.004. For a text token index, quantize and skip pooling.
  Measure pooling per modality; do not carry a pooling verdict across.
  Confirmed on a second image corpus (ShiftProject: pool2 +0.007, pool2 +
  1-bit +0.003). (`neomme-remex-quant/RESULTS.md`, findings 2, 9 and 12)
