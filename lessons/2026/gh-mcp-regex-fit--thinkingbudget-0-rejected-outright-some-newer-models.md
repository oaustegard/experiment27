+++
id = "gh-mcp-regex-fit--thinkingbudget-0-rejected-outright-some-newer-models"
kind = "gotcha"
title = "`thinkingBudget: 0` is rejected outright by some newer models — check before relying on the entry below"
source = "2026:gh-mcp-regex-fit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1725"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`thinkingBudget: 0` is rejected outright by some newer models — check before
  relying on the entry below.** On **gemini-3.5-flash-lite** it is a hard
  `HTTP 400 INVALID_ARGUMENT`: thinking cannot be disabled at all. Dynamic
  (`-1`) works, but spends thinking tokens on everything — measured 2026-08-19,
  *"Reply with exactly: ok"* cost **90 thought tokens for a 1-token answer**, and
  at `maxOutputTokens=16` it returned `finishReason=MAX_TOKENS` with empty text
  (13 thought tokens), which is the silent-empty trap below reproduced on a model
  where the documented fix is unavailable. Omitting `thinkingConfig` entirely is
  the workaround. Two consequences: probe the model before assuming budget=0 is
  accepted, and **do not price a "cheap" thinking-mandatory model on its per-token
  rate** — a high-throughput helper on Flash-Lite pays a thinking tax on every
  trivial request. Related: a 4xx that is not 429 will never succeed, so fail fast
  rather than retrying — five backoff attempts turned a 0.8 s answer into minutes
  when probing four model names. (`gh-mcp-regex-fit/gemini_client.py`)
