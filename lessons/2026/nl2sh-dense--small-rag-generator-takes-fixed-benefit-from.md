+++
id = "nl2sh-dense--small-rag-generator-takes-fixed-benefit-from"
kind = "gotcha"
title = "A small RAG generator takes a fixed benefit from having an exemplar and no graded benefit from a better one — test with a names-only control before building a reranker for it"
source = "2026:nl2sh-dense"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3541"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A small RAG generator takes a fixed benefit from having an exemplar and no
  graded benefit from a better one — test with a names-only control before
  building a reranker for it.** Gemma 3 270M routing, with the gold utility
  guaranteed present so only the attached text varies: **name only 0.451**, its
  first tldr example **0.640**, the example a query-relevance pass selects
  **0.640** (identical), its whole page 0.610. So the documentation is read — it
  is worth +0.189, most of what fine-tuning bought — and query-relevant selection
  of *which* example moves 4 queries and loses 3 (p = 1.0). One example anchors
  the output format and the utility's argument shape; a better-matched one adds
  nothing the model can use, and more text is slightly worse. The practical
  consequence is that a retrieval tier feeding a model this size should spend its
  effort on producing the right k *entities*, each with any one exemplar, and not
  on selecting passages within them. The names-only arm is the load-bearing
  control: without it "the right example does not matter" reads as "the text does
  not matter", which is false by 0.189. (`nl2sh-dense/fullsystem_dense.py
  --source-form`)
