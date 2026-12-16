+++
id = "te-bridges--cloudflare-ai-gateway-throttles-hard"
kind = "gotcha"
title = "Cloudflare AI Gateway throttles hard"
source = "2026:te-bridges"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1699"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Cloudflare AI Gateway throttles hard.** Start LLM batch concurrency at **2**,
  not 4 or 12. `phase-a-bridges` learned 12→4→2; `te-bridges` started at 4
  anyway and lost 18–20% of extractions to exhausted retries.
