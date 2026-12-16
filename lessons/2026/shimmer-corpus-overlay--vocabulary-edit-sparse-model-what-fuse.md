+++
id = "shimmer-corpus-overlay--vocabulary-edit-sparse-model-what-fuse"
kind = "method"
title = "A vocabulary edit for a sparse model, and what to fuse with it (shimmer-corpus-overlay)"
source = "2026:shimmer-corpus-overlay"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6665"
section = "Not done"
tags = []
supersedes = []
+++
### A vocabulary edit for a sparse model, and what to fuse with it (shimmer-corpus-overlay)

- **Ask a small model for aliases of the corpus's fragmented terms before building a dictionary by hand.**
  Claude Haiku, sent 2,864 terms from the MSD catalog with one sentence each, returned an alias list that
  scored 0.864 recall@10 as a Shimmer overlay against 0.842 for the HGNC-plus-catalog dictionary
  (+0.022 [-0.002, 0.043]) and 0.623 stock, for $0.11. It works where the model knows the names (genes,
  proteins); names no model has seen were not tested. (`shimmer-corpus-overlay/results/msd.json`)
- **Append the concept token after the surface instead of replacing the surface.** The development grid
  picked append for every arm on all three sets (replace scores were not kept). The same hand dictionary
  scored 0.842 appended here and 0.806 replaced in the `shimmer/domain-msd` harness, which differs in other ways. (`shimmer-corpus-overlay/results/msd.json`)
- **Do not use embedding neighbours as synonym links in a catalog.** Links to the 8 nearest terms in blink-8M
  or Ettin-17m cost 0.015 recall@10 on MSD. Sentence
  co-occurrence (PPMI) links added 0.020. (`shimmer-corpus-overlay/results/msd.json`)
- **A synonym edit pays only where queries and documents use different names.** On SciFact and NFCorpus every
  overlay was within 0.006 nDCG@10 of stock but the alias list on SciFact (+0.012). Measure the stock
  model's per-form recall first. (`shimmer-corpus-overlay/results/scifact.json`)
- **A weak single-vector embedder still adds to Shimmer in fusion.** Ettin-17m at 128 tokens scores 0.18
  below Shimmer on SciFact alone and adds 0.016 fused (0.026 with its text-only LoRA). z-score fusion over
  each side's top 100; the partner weight picked on development queries was 0.5 for 8 of 14 fusions on
  SciFact and ranged from 0.125 to 4 on NFCorpus. BM25 fused in adds as much on SciFact (+0.015) and less
  on NFCorpus (+0.002). (`shimmer-corpus-overlay/results/partners_scifact.json`)
- **Try MaxSim over an embedder's token states before training a late-interaction head.** The packed
  Ettin-17m, untrained for it, scored 0.587 on SciFact that way against 0.510 pooled (+0.077 [0.043, 0.108]); the trained
  `mxbai-edge-colbert-v0-17m` scores 0.731. (`shimmer-corpus-overlay/results/partners_scifact.json`)
- **Without labelled queries, add a Shimmer overlay at row weight 1.** The alias list's best weight on MSD (8)
  costs SciFact 0.09 nDCG@10 below stock; at 1 it scored at or above stock on all three sets' development
  queries. (`shimmer-corpus-overlay/results/g_sweep_dev.json`)
- **Order ties explicitly when a list feeds a cache or a batch.** `Counter.most_common` orders equal counts by
  insertion, which for strings collected through a set follows per-process hash randomisation; the term
  batches sent to Haiku changed between runs until ties were sorted by key. (`shimmer-corpus-overlay/mine.py`)
- **`pip install pylate` downgrades torch.** It pulled torch 2.11.0 over 2.15.0; reinstall the CPU wheel
  after it.
