+++
id = "monad-weight-edit--monad-s-layers-cannot-removed-without-retraining"
kind = "negative"
title = "Monad's layers cannot be removed without retraining (monad-weight-edit)"
source = "2026:monad-weight-edit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4889"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### Monad's layers cannot be removed without retraining (monad-weight-edit)

Decode latency in Monad tracks depth: 11.8 ms per token for 64 layers on a Mac GPU. Dropping layers would be the obvious
training-free speedup, but removing the least important single layer costs 0.045 nats of KL against the full model's
next-token predictions on its own outputs, and eight greedily chosen layers cost 0.57. Pruning it would need fine-tuning after.
