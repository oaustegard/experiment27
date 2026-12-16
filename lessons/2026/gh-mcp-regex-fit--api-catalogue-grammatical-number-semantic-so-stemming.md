+++
id = "gh-mcp-regex-fit--api-catalogue-grammatical-number-semantic-so-stemming"
kind = "gotcha"
title = "In an API catalogue grammatical number is semantic, so stemming and lemmatisation delete the most discriminative token you have"
source = "2026:gh-mcp-regex-fit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2481"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **In an API catalogue grammatical number is semantic, so stemming and
  lemmatisation delete the most discriminative token you have.** Plural names a
  list endpoint, singular a fetch-one. Lemmatising collapsed `branches` (idf
  4.37) to `branch` (2.76) and `issues` (2.98) to `issue` (1.66), dropping
  method-accuracy-given-tool from 1.000 to 0.500; Porter stemming merged 96 stems
  across `tag`/`tags` (`get_tag` vs `list_tags`), `workflow`/`workflows`,
  `commit`/`commits`, for 16 fixed against 83 broken on one split. Two
  independent implementations reached this by different routes. The exception:
  stemming *helps* recall@10 (0.892 -> 0.960), pulling gold into a shortlist
  while pushing it off the top — **stem if you are shortlisting, not if you are
  deciding.** (`gh-mcp-regex-fit/bm25_arms.py`, `spacy_arms.py`)
