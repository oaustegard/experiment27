+++
id = "gh-mcp-regex-fit--truncating-schema-text-harness-silently-handicaps-every"
kind = "gotcha"
title = "Truncating schema text in a harness silently handicaps every arm that reads it — measure the cap before trusting a \"the schema lacks the words\" finding"
source = "2026:gh-mcp-regex-fit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2540"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Truncating schema text in a harness silently handicaps every arm that reads
  it — measure the cap before trusting a "the schema lacks the words" finding.**
  A 240-character cap on parameter descriptions cut the `method` enum glosses on
  exactly the three GitHub MCP dispatchers that document them (`pull_request_read`
  kept 3 of 9). Rebuilding at full length doubled the glossed text and moved
  held-out accuracy only 0.200 -> 0.224, so the finding survived — but it was the
  harness, not the catalogue, that was being measured until it was checked.
  (`gh-mcp-regex-fit/catalogue.py --full`)
