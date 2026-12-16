+++
id = "modernbert-bidirectionality--untrained-mask-ablation-ranks-what-trained-model"
kind = "method"
title = "An untrained mask ablation ranks what a trained model uses, not what a model can be trained to use"
source = "2026:modernbert-bidirectionality"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5704"
section = "Not done"
tags = []
supersedes = []
+++
### An untrained mask ablation ranks what a trained model uses, not what a model can be trained to use

On `ettin-encoder-32m`, masking the trained model down to "bidirectional in
the 4 global layers, causal elsewhere" kept 43% of the bidirectional benefit
and "8-token lookahead in every layer" kept 65%. Adapting the causal twin
`ettin-decoder-32m` to the same two masks for 6M tokens reversed the order:
the layer cut recovered 104% of what full bidirectionality recovered, the
lookahead 86%. Training repairs a cut that leaves most layers doing their
pretrained job and only partly repairs one that changes every layer's input
and caps the right-context horizon. A floor measured by ablation is a floor
for that checkpoint; it does not order adaptation targets, and a
recommendation about what to train should wait for the training run
(five arms at 32M parameters cost 2.5 hours on 4 vCPU). Pre-register both,
score the ablation prediction against the trained result.
(`modernbert-bidirectionality/`)
