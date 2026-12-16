+++
id = "handwritten-retrieval-fable--treceval-reads-scores-32-bit-floats-breaks"
kind = "gotcha"
title = "`trec_eval` reads scores as 32-bit floats and breaks ties by doc id (handwritten-retrieval-fable)"
source = "2026:handwritten-retrieval-fable"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3905"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
### `trec_eval` reads scores as 32-bit floats and breaks ties by doc id (handwritten-retrieval-fable)

ArguAna has 109 passage texts stored twice under different ids, so any text-only scorer produces exact ties, and `pytrec_eval` then orders the tied documents by id, descending. The qrels mark one copy relevant, so the id decides the score for 218 of 1,406 queries. A jitter of 1e-7 added to float64 scores does not fix it, because the scores are cast to float32 on the way in. Emit ranks (`100 - i`) as scores after sorting with the jitter, and average a few seeds. The affected queries scored 55.95 against 77.37 for the rest. The duplicates themselves are listed under "ArguAna's corpus has traps for retrieval and evaluation". (`handwritten-retrieval-fable/arg_final.py`)
