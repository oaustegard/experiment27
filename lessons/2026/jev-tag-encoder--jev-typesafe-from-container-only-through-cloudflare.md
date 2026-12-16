+++
id = "jev-tag-encoder--jev-typesafe-from-container-only-through-cloudflare"
kind = "gotcha"
title = "Jev (TypeSafe) from a container: only through the Cloudflare AI Gateway, and the gateway caps *(Superseded 2026-10-18 for CCotw sessions: `TYPESAFE_API_KEY` is in the env and `POST https://api.typesafe.ai/v1/systemone` with `Authorization: Bearer` works directly, ~160 ms median, no 50/min gateway cap observed over 1,200 calls at 8-way concurrency; `jev-prose-lint/jev_judge.py`.)* it at 50 requests per minute"
source = "2026:jev-tag-encoder"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1847"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Jev (TypeSafe) from a container: only through the Cloudflare AI Gateway, and the gateway caps *(Superseded 2026-10-18 for CCotw sessions: `TYPESAFE_API_KEY` is in the env and `POST https://api.typesafe.ai/v1/systemone` with `Authorization: Bearer` works directly, ~160 ms median, no 50/min gateway cap observed over 1,200 calls at 8-way concurrency; `jev-prose-lint/jev_judge.py`.)*
  it at 50 requests per minute.** The TypeSafe key lives in the gateway (BYOK): POST
  `/accounts/$CF_ACCOUNT_ID/ai/run` with `{"model": "typesafe/jev", "input": {"state", "questions"}}`
  and header `cf-aig-gateway-id`; without that header Workers AI answers 402 code 2021
  "Insufficient balance". The gateway's own config (`GET
  /accounts/{acct}/ai-gateway/gateways/{id}` with `CF_API_TOKEN`) reads `rate_limiting_limit: 50,
  interval: 60, technique: fixed`; over it the gateway returns 429 code 2003 with no Retry-After.
  Exponential backoff into a fixed window halved throughput (~0.4 docs/s); a client-side pacer at
  48/min held it at the cap. The cap is shared with the `delegating-with-context` hook. TypeSafe
  bills input tokens only ($0.042/Mtok); `output_tokens` is the fixed size of the answer map
  (~19 per Noul) and is not billed, so the question strings are the cost. Pass
  `cf-aig-skip-cache: true` for any latency or determinism measurement. (`jev-tag-encoder/jev.py`)
