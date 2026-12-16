+++
id = "monad-weight-edit--loop-direction-can-attention-sink-direction-disguise"
kind = "negative"
title = "A loop direction can be the attention-sink direction in disguise (monad-weight-edit)"
source = "2026:monad-weight-edit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4870"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### A loop direction can be the attention-sink direction in disguise (monad-weight-edit)

In PleIAs Monad (56M parameters, 64 layers at width 256), a loop is greedy decoding repeating the same tokens until the token
limit. The difference of means between residual states inside loops and in answers that finished gave a near-perfect loop
detector (AUROC 0.99 at layer 33). Removing that direction from every layer's o_proj and down_proj made 98% of answers loop. The
direction had cosine −0.77 with token 0's residual, where the massive activation behind the attention sink lives (token 0 has a
residual norm of 15,285 against a typical 228), and its strongest MLP writers were the sink's massive-activation neurons. Before ablating a behaviour direction, check its
cosine with the first token's residual and project that component out. In Monad, the loop direction minus its sink component
is written mostly by attention at layers 27–34; removing it from those eight attention output projections cut loops from 34% to
6% of answers on a 500-prompt test set. Also run a random-direction control: removing a random direction from every layer's
output raised loops on Monad's 192-prompt design set from 30% to 51%.
