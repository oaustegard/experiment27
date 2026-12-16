+++
id = "handwritten-retrieval-fable--ranker-trained-label-free-features-can-still"
kind = "gotcha"
title = "A ranker trained on label-free features can still memorise documents: cross-validate with document-disjoint folds (handwritten-retrieval-fable)"
source = "2026:handwritten-retrieval-fable"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3901"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
### A ranker trained on label-free features can still memorise documents: cross-validate with document-disjoint folds (handwritten-retrieval-fable)

LambdaMART over about 50 label-free score features on SciFact gained 3.79 nDCG@10 over a linear fusion with random query folds and −0.41 with folds built from connected components of the query–document relevance graph, so that no relevant document is in two folds. Raw scores such as query likelihood carry document length, which is enough of a fingerprint for trees to learn "this document is often relevant". On test the same ranker gained 7.97 on claims with a near-copy in training and lost 1.37 on the rest. 196 of 300 SciFact test claims share a relevant document with a training claim, and all 323 NFCorpus test queries do, so a random-fold or train-to-test gain on either dataset says little about a new corpus. A linear fusion with under 20 weights does not have the capacity to do this. The entry "SciFact's train and test splits share negated sibling claims" reaches the same advice from a document-length feature; this one isolates the effect with the folds. (`handwritten-retrieval-fable/sf_cv.py`, `results/scifact_cv.json`)
