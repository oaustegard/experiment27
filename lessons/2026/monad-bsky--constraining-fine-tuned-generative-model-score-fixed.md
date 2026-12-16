+++
id = "monad-bsky--constraining-fine-tuned-generative-model-score-fixed"
kind = "gotcha"
title = "Constraining a fine-tuned generative model to score a fixed label set can cost more than the hallucinations it prevents"
source = "2026:monad-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2556"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Constraining a fine-tuned generative model to score a fixed label set can
  cost more than the hallucinations it prevents.** Scoring Monad's 18 declared
  tool names by `log P(name)` and taking the argmax makes undeclared names
  unreachable and yields a softmax confidence, but scored **0.241** routable
  against **0.481** for letting the same model generate freely — top-3 only
  0.407. Verified against a harness bug with independent full forward passes
  sharing no KV cache. A model trained to emit a derivation then a call does not
  carry its decision in the marginal at one token position; a decode grammar
  constrains the *path* and preserves generation dynamics, label scoring does
  not. (`monad-bsky/classifier.py`)
