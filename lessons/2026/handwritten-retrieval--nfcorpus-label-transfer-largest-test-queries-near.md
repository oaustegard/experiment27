+++
id = "handwritten-retrieval--nfcorpus-label-transfer-largest-test-queries-near"
kind = "gotcha"
title = "NFCorpus label transfer is largest for test queries near a training query (handwritten-retrieval)"
source = "2026:handwritten-retrieval"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3893"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
### NFCorpus label transfer is largest for test queries near a training query (handwritten-retrieval)

NFCorpus queries are NutritionFacts.org page titles, and pages on one topic cite the same papers. Carrying training labels into documents moved a text-feature ranker from 33.9 to 35.3 on the 73 test queries whose nearest training query is below cosine 0.3, and from 40.5 to 54.8 on the 96 at 0.7 or more. Report the split by neighbour similarity alongside any number that uses NFCorpus training qrels. (`handwritten-retrieval/RESULTS.md`)
