+++
id = "nl2sh-dense--rewriting-corpus-beat-every-retrieval-technique-tried"
kind = "gotcha"
title = "Rewriting the corpus beat every retrieval technique tried against it, and it is the cheapest thing on the list"
source = "2026:nl2sh-dense"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3441"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Rewriting the corpus beat every retrieval technique tried against it, and it
  is the cheapest thing on the list.** Documentation is written in the vocabulary
  of the thing documented; requests arrive in the vocabulary of the goal. A
  `gemini-3.5-flash-lite` pass over 6,397 shell-documentation pages — adding a
  normalized summary, a category, 4-8 goal-level phrasings a user would type
  without knowing the tool's name, and a short disambiguation, with the original
  examples kept verbatim — took gold-in-sources from 0.311 to **0.427** on BM25
  alone (24 wins / 5, p = 0.0005) and end-to-end routing from 0.128 to **0.226**
  (p = 0.0052), against 0.201 for a trained query adapter and 0.165 for adding a
  dense arm. **2 hours 5 minutes at concurrency 2, one refusal in 6,397 pages**,
  and it composes with the adapter for 0.555 / 0.250. Reach for the corpus before
  the retriever: Pleias' Redline reports the same ordering for a 321M offline
  legal assistant — "most of the project's effort went not into the model but
  into converting the Guidebook into a corpus a small model can use reliably".
  (`nl2sh-dense/enrich.py`, pleias.ai/blog/local-ai-for-knowledge)
