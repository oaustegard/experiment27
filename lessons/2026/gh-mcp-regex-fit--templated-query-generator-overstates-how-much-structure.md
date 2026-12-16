+++
id = "gh-mcp-regex-fit--templated-query-generator-overstates-how-much-structure"
kind = "gotcha"
title = "A templated query generator overstates how much structure a real request carries, and every regex-router number in this repo is measured on the easy side of that gap"
source = "2026:gh-mcp-regex-fit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2401"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A templated query generator overstates how much structure a real request
  carries, and every regex-router number in this repo is measured on the easy
  side of that gap.** Over the same 79 GitHub MCP routing targets, generated
  queries contained the `owner/repo` their tool requires **61-77%** of the time
  and had every required argument extractable **56-66%** of the time;
  hand-authored queries scored **13.5%** and **14.9%**. A template that renders
  `{pr}` renders it every time, while a person says "go ahead and merge it" —
  the referent was established several turns earlier. `monad-bsky`'s 0.833 was
  scored on 62 queries that all carried their handle, post URI or DID. Before
  trusting any structural router's eval, measure cue presence on requests you
  did not generate; and note the collapse is worse for argument *binding* than
  for tool choice, so a deterministic prefilter belongs on conversation state
  rather than on the current sentence. (`gh-mcp-regex-fit/context_probe.py`)
