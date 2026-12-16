+++
id = "modernbert-bidirectionality--causal-mask-bidirectional-encoder-distribution-shift-not"
kind = "method"
title = "A causal mask on a bidirectional encoder is a distribution shift, not a \"no right context\" baseline"
source = "2026:modernbert-bidirectionality"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5671"
section = "Not done"
tags = []
supersedes = []
+++
### A causal mask on a bidirectional encoder is a distribution shift, not a "no right context" baseline

Applying a causal mask to every layer of `answerdotai/ModernBERT-base` gives a
masked-LM cross-entropy of 23.5 nats, above the 10.8 of a uniform guess over
its vocabulary; the same model fed only the tokens up to the masked position
plus `[SEP]`, under its own bidirectional attention, scores 6.5. The 17-nat
difference is the model operating on representations it never saw in training
(a `[CLS]` that attended only to itself, sink tokens that cannot be reached),
not information it lacks. Any "fraction of the bidirectional benefit retained"
computed against the all-causal arm inflates every partial arm (a punctuation
anchor arm reads 0.83 against it and 0.20 against the truncated reference).
Use the truncation reference for the denominator, report the all-causal number
as the collapse it is, and add a variant that leaves the special tokens readable
so sink loss and information loss can be told apart. ettin-encoder-32m, same
recipe, does not collapse (8.3 vs 7.4), so check per checkpoint.
(`modernbert-bidirectionality/`)
