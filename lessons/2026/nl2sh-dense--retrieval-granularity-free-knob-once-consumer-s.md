+++
id = "nl2sh-dense--retrieval-granularity-free-knob-once-consumer-s"
kind = "gotcha"
title = "Retrieval granularity is a free knob once the consumer's context window allows it, and larger units won on both arms"
source = "2026:nl2sh-dense"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3511"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Retrieval granularity is a free knob once the consumer's context window
  allows it, and larger units won on both arms.** The shell-documentation corpus
  was chunked to one tldr example per document for Pleias' 4k window. Grouping
  its 31,169 chunks into the **6,397 source pages** they came from lifted BM25
  alone from 0.262 to 0.323 gold-in-sources at no cost in disk, encoder or query
  time, and lifted every hybrid arm by a similar margin (best chunk-level 0.354,
  best page-level 0.390). A whole page carries the vocabulary any one example
  omits, and a mean-pooled vector over a page summarises what a utility is for
  better than a vector over one example line. But **feeding** the whole page to
  the generator did nothing (0.159 vs 0.165 routing, and 0.610 vs 0.640 under
  oracle sources): the index wants pages, the prompt does not. Re-check
  granularity whenever the model downstream changes its context budget.
  (`nl2sh-dense/dense_index.py:page_chunks`)
