+++
id = "handwritten-retrieval--scifact-s-train-test-splits-share-negated"
kind = "gotcha"
title = "SciFact's train and test splits share negated sibling claims (handwritten-retrieval)"
source = "2026:handwritten-retrieval"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3889"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
### SciFact's train and test splits share negated sibling claims (handwritten-retrieval)

126 of SciFact's 300 test claims have a training claim at word TF-IDF cosine 0.7 or more, usually the same sentence negated or with one number changed ("...is effective at decreasing homelessness" / "...is not effective..."), and 99% of those pairs cite the same paper. Anything fit on SciFact's training qrels can score through the sibling. A LambdaMART ranker with features that carry training labels into documents scored 85.7 on test against 72.1 for the same ranker on text features. On the 111 test claims with no training claim above cosine 0.3 it added 0.3. On a held-out slice of train that keeps siblings together, BM25 over the label-expanded documents scored 71.6 against 74.4 for plain BM25. A ranker with a per-document constant (document length) and a random early-stopping split scored 73.7, against 67.2 without the feature and with a sibling-grouped split (both changed at once). If you fit anything on SciFact train: group claims that share a judged document before any split, keep per-document constants out of the features, and report test claims with no close training neighbour separately. (`handwritten-retrieval/RESULTS.md`)
