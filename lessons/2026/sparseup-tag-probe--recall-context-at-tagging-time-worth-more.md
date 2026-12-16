+++
id = "sparseup-tag-probe--recall-context-at-tagging-time-worth-more"
kind = "method"
title = "Recall context at tagging time is worth more than the tagger; control it with a no-model copy"
source = "2026:sparseup-tag-probe"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5788"
section = "Not done"
tags = []
supersedes = []
+++
### Recall context at tagging time is worth more than the tagger; control it with a no-model copy

Giving gemini-3.5-flash-lite the tags of a memory's five nearest older
neighbours (by gte-small) took its tags' retrieval of cited memories from R@10
0.461 to 0.565 and agreement with the original tags from 0.21 to 0.34 Jaccard.
Tagging each memory with the plain union of those neighbours' tags, no model,
scored 0.581 at k = 10 and 0.756 at k = 50; the model won only MRR (0.397 vs
0.342) by producing six tags instead of thirty. Any "LLM with retrieved
context" tagging result needs that no-model control, because the context is
itself a retrieval and its tags are a projection of the embedding
neighbourhood. (`sparseup-tag-probe/RESULTS.md`, round 5)
