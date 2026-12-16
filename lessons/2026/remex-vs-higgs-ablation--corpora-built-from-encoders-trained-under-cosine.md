+++
id = "remex-vs-higgs-ablation--corpora-built-from-encoders-trained-under-cosine"
kind = "gotcha"
title = "Corpora built from encoders trained under cosine cannot test anything about vector norms"
source = "2026:remex-vs-higgs-ablation"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3421"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Corpora built from encoders trained under cosine cannot test anything
  about vector norms.** BGE-family raw norms vary by CV 1.4–2.7%, so
  inner-product retrieval on them is nearly the same problem as cosine, and any
  "exact norm vs per-block scale" comparison reads null for a reason that has
  nothing to do with the methods. If an axis touches norms, put a corpus with
  real spread in the design *before* running: GloVe-100 is CV 20%, raw
  fashion-mnist pixels CV 31%, both one `curl` from ann-benchmarks.com and
  needing no encoder. Measured across four corpora spanning CV 1.4%–31%, the
  axis-B effect is flat everywhere (+0.0003 to +0.0017), so the null is real —
  but it took the wide-spread corpora to know that rather than assume it.
  (`remex-vs-higgs-ablation/build_corpora.py::build_fmnist`)
