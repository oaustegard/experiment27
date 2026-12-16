+++
id = "remex-vs-higgs-ablation--score-cosine-cosine-divide-x"
kind = "gotcha"
title = "Score cosine as cosine: divide by ‖x̂‖"
source = "2026:remex-vs-higgs-ablation"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3380"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Score cosine as cosine: divide by ‖x̂‖.** Ranking quantized documents by
  the bare inner product `q·x̂` silently rewards codecs whose reconstruction
  norm happens to be constant and penalises those with norm spread — which is
  a property of the *codebook shape*, not of retrieval quality. A 1-bit scalar
  quantizer emits ±c on every coordinate, so ‖x̂‖ = c√d is constant **by
  construction** and it pays nothing; an m-dimensional VQ grid's ‖x̂‖ varies
  (CV ≈ 1%). Measured on 750 arXiv abstracts at 1 bit, the VQ arm scored
  recall@10 0.663 against the scalar arm's 0.686 *despite* better MSE (+0.50 dB)
  and better mean reconstruction cosine (0.823 vs 0.799); renormalising the
  reconstruction flipped it to 0.689 and the ordering agreed with the
  distortion numbers again. Left alone this reads as a genuine
  "scalar wins at low rate" reversal. `jina-remex-vs-remax/score_fidelity.py`
  and the first version of `remex-vs-higgs-ablation` both had it, so check any
  harness in this repo that scores `Q @ Xhat.T`. Keep reconstruction MSE on the
  *raw* reconstruction so it stays a property of the codec.
  (`remex-vs-higgs-ablation/run_ablation.py::Reference.score`)
