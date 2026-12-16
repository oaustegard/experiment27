+++
id = "bts-coordinates--retrieval-depth-likelier-cause-missing-target-than"
kind = "method"
title = "Retrieval depth is a likelier cause of a missing target than query quality"
source = "2026:bts-coordinates"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:89"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
- **Retrieval depth is a likelier cause of a missing target than query quality.**
  The first pool for the `bts-coordinates` P2 case missed its target and looked
  like a failure of the blind term hypotheses. The target sat at rank 77 of a
  query that was already in the blind set; the per-query cap was 40. Check the
  cap before rewriting the queries, because rewriting queries until the target
  appears is how the answer leaks into the corpus. (`bts-coordinates/fetch_corpus.py`)
