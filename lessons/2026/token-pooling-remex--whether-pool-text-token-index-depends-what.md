+++
id = "token-pooling-remex--whether-pool-text-token-index-depends-what"
kind = "gotcha"
title = "Whether to pool a text token index depends on what 1 bit costs, so measure the 2-bit-to-1-bit drop on the unpooled tokens before choosing"
source = "2026:token-pooling-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3247"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Whether to pool a text token index depends on what 1 bit costs, so measure
  the 2-bit-to-1-bit drop on the unpooled tokens before choosing.** On the
  Hugging Face pooling-aware ModernBERT ColBERT and its baseline (128-d,
  centered remex), unpooled 1-bit costs −0.055 / −0.029 nDCG@10 (SciFact /
  NFCorpus), and at the same ~5 KB/doc pool factor 4 at 4 bits beats it by
  +0.044 / +0.022 (aware) and +0.034 / +0.012 (baseline), every CI clear of
  zero; pool factor 2 at 2 bits ties pool factor 4 at 4 bits. At ~10 KB/doc
  (2-bit vs pool2 at 4-bit) it is a wash, because ≥2 bits is already nearly
  free. The older "quantize and skip pooling" verdicts came from NeoMME, where
  1-bit cost only −0.013, and from mxbai-edge, where the pooled arm was coded
  *uncentered*. Pooling-aware training itself moved pooling's loss by about
  +0.01 on SciFact and ~0 on NFCorpus (1 of 12 CIs clear of zero): a
  300-query corpus cannot resolve the post's NanoBEIR gain.
  (`token-pooling-remex/RESULTS.md`)
