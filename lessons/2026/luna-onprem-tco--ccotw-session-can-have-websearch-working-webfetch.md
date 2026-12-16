+++
id = "luna-onprem-tco--ccotw-session-can-have-websearch-working-webfetch"
kind = "gotcha"
title = "A CCotw session can have `WebSearch` working and `WebFetch` blocked for every domain — research is still possible, but every figure becomes secondary, and the writeup has to say so"
source = "2026:luna-onprem-tco"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1564"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A CCotw session can have `WebSearch` working and `WebFetch` blocked for
  every domain — research is still possible, but every figure becomes
  secondary, and the writeup has to say so.** On 2026-08-15 the agent proxy
  returned `EGRESS_BLOCKED` to `WebFetch` and `CONNECT tunnel failed, response
  403` to `curl` for openai.com, openrouter.ai, artificialanalysis.ai, eia.gov,
  pepco.com, venturebeat.com, together.ai and deepseek.ai — every primary
  source `luna-onprem-tco` needed — while `WebSearch` answered normally.
  `curl -sS "$HTTPS_PROXY/__agentproxy/status"` reported `"selective": false`
  and an empty `recentRelayFailures`, i.e. **the status endpoint does not
  surface the allowlist**, so probing a URL is the only way to learn it is
  blocked. Consequences worth planning for: search-result *summaries* are the
  research channel, so numbers arrive already paraphrased by a model, and two
  of them in that session were visibly wrong (a "27B dense" parameter count for
  a closed model, and a per-seat token figure ~7× any plausible value) —
  reconciling several summaries against each other is the only available
  cross-check. Tag every constant with its provenance at capture time rather
  than reconstructing it later; `luna-onprem-tco/params.json` carries a
  `confidence` field per row and `recheck.py` fails if one is missing.
