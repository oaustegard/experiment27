+++
id = "embed-lora-creator--lora-embedder-can-trained-from-corpus-alone"
kind = "gotcha"
title = "A LoRA for an embedder can be trained from the corpus alone, with one sentence of a passage as the query"
source = "2026:embed-lora-creator"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2185"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A LoRA for an embedder can be trained from the corpus alone, with one sentence of a passage as the
  query.** Inverse-cloze pairs (a sentence against its passage without it) with in-batch negatives, rank 2 on
  every layer of the Ettin-17m embedder in its 11.6 MB int8 file, output matrix frozen, 300 steps of 32 pairs:
  mean nDCG@10 over three seeds went from 0.510 to 0.546 on SciFact and from 0.256 to 0.276 on NFCorpus. The
  starting scores are low because the page reads 128 tokens of a passage. Training on a data set's own
  training queries in place of the text pairs scored 0.585 on SciFact and 0.249 on NFCorpus, below its
  starting score; alternating the two kinds of pair scored 0.569 and 0.275. Filling a batch with a passage's
  nearest neighbours under the starting model matched random batches on SciFact and led by 0.005 on NFCorpus.
  (`embed-lora-creator/RESULTS.md`)
