+++
id = "shimmer-teacher--static-sparse-model-s-quality-does-not"
kind = "method"
title = "A static sparse model's quality does not come from its distillation teacher (shimmer-teacher)"
source = "2026:shimmer-teacher"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6698"
section = "Not done"
tags = []
supersedes = []
+++
### A static sparse model's quality does not come from its distillation teacher (shimmer-teacher)

Shimmer, a sparse retrieval model with no network at query time, gives each vocabulary token a "code": a weight for
the token itself plus links to related tokens. Both are a closed form of a static embedding table (blink-8M): the
token's norm is its weight, and its nearest neighbours are its links. On four BEIR sets (nDCG@10), the weights alone
score like corpus IDF and level with BM25 (0.409 vs 0.410), and the links add the margin (0.425). Taking the links
from EmbeddingGemma-2 instead of blink-8M (each token embedded on its own, cosines quantile-matched to blink's) costs
0.005, and EmbeddingGemma-2's unit-norm outputs carry no weights. Before proposing "same recipe, stronger teacher" for
a static model, check what shaped the table you want to beat: blink-8M's was shaped by contrastive training on 96M
pairs, not by its bge-base teacher. A token-at-a-time distill also gives a word fragment (`##ing`) the same vector as
the whole word (`ing`). See
[`shimmer-teacher/RESULTS.md`](shimmer-teacher/RESULTS.md).
