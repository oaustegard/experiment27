+++
id = "monad-bsky--do-not-attribute-copying-failure-tokenizer-vocabulary"
kind = "gotcha"
title = "Do not attribute a copying failure to tokenizer vocabulary without measuring both tokenizers"
source = "2026:monad-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2609"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Do not attribute a copying failure to tokenizer vocabulary without measuring
  both tokenizers.** The obvious story — Monad's 8,192-piece prose vocabulary
  shatters handles and DIDs — was written into a draft and is false: Cactus
  Needle carries **the same 8,192 pieces** and segments the same strings
  identically (`austegard.com` is `['a','ust','eg','ard','.','com']` in both;
  111 vs 109 pieces over ten identifiers). The cause that survives is the
  training objective, and the evidence is that Needle's *base* weights, never
  exposed to the experiment's data, already copy at 0.780.
  (`monad-bsky/ERRORS.md` #1)
