+++
id = "gh-mcp-regex-fit--lexical-ranker-good-shortlister-poor-router-measure"
kind = "gotcha"
title = "A lexical ranker is a good shortlister and a poor router; measure recall@k before judging it by top-1"
source = "2026:gh-mcp-regex-fit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2492"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A lexical ranker is a good shortlister and a poor router; measure recall@k
  before judging it by top-1.** BM25 over training queries scored 0.635 top-1 on
  hand-authored GitHub MCP requests but **0.851 at k=5 and 0.919 at k=10** over
  79 targets, at 0.03 ms. That reframes tool-catalogue sizing: `needle-bsky`
  measured a fixed ~750 ms penalty for declaring a sixth tool to Cactus Needle,
  and a 0.03 ms shortlist keeping 85% recall at k=5 is how not to pay it. Also:
  **RRF lost to weighted sum at every weight** (0.554 vs 0.622) because the two
  component arms were of very unequal quality and only a weighted sum can
  down-weight the weak one. (`gh-mcp-regex-fit/bm25_arms.py`)
