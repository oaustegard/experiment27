+++
id = "handwritten-retrieval-fable--beir-nfcorpus-train-qrels-are-all-grade"
kind = "gotcha"
title = "BEIR NFCorpus train qrels are all grade 1; tune on dev (handwritten-retrieval-fable)"
source = "2026:handwritten-retrieval-fable"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3913"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
### BEIR NFCorpus train qrels are all grade 1; tune on dev (handwritten-retrieval-fable)

Dev and test carry grades 1 and 2, train only 1. A pseudo-relevance feedback pass tuned on train gained 0.9 there and nothing on dev; tuned on one half of dev it lost on the other half. The two dev halves score 37.9 and 31.1 with the same system, so a dev difference under half a point is noise. (`handwritten-retrieval-fable/second.py`)
