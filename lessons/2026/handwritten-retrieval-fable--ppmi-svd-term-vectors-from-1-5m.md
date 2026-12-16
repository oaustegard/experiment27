+++
id = "handwritten-retrieval-fable--ppmi-svd-term-vectors-from-1-5m"
kind = "gotcha"
title = "PPMI-SVD term vectors from a 1.5M-abstract PubMed sample, used as soft term coverage (handwritten-retrieval-fable)"
source = "2026:handwritten-retrieval-fable"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3909"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
### PPMI-SVD term vectors from a 1.5M-abstract PubMed sample, used as soft term coverage (handwritten-retrieval-fable)

62 files of the PubMed baseline (2.4 GB download, about 15 minutes with 3 parallel fetches) reduce to 836 MB of title, abstract and MeSH text. For 18,176 target-corpus stems, sentence co-occurrence plus co-occurrence with MeSH headings, smoothed positive PMI and a 300-dimension randomised SVD take about 15 minutes on 4 vCPUs. The view that paid was not centroid cosine but soft coverage: a query term counts as present in a document that holds one of its 10 nearest neighbour terms (cosine at least 0.45), IDF-weighted. Added to a BM25 / TF-IDF / LSA fusion it was worth 0.97 nDCG@10 on SciFact test and 0.80 on NFCorpus. Swapping corpus document frequencies for PubMed ones did not help. (`handwritten-retrieval-fable/pubmed_vec.py`, `emb_views.py`)
