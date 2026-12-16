+++
id = "handwritten-retrieval--arguana-s-corpus-has-traps-retrieval-evaluation"
kind = "gotcha"
title = "ArguAna's corpus has traps for retrieval and evaluation (handwritten-retrieval)"
source = "2026:handwritten-retrieval"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3897"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
### ArguAna's corpus has traps for retrieval and evaluation (handwritten-retrieval)

Every ArguAna query is itself a corpus passage, and 108 query ids are not in the corpus, so match the query by text. 109 passages appear twice under different ids, and 5 qrels point at missing documents. Only `test-*` passages have a title, so indexing titles rewards split membership. Arguments open with a short heading followed by two spaces and replies do not; that layout cue alone took word TF-IDF from 51.6 to 62.7 nDCG@10. (`handwritten-retrieval/RESULTS.md`)
