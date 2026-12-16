+++
id = "haiku-swarm-poc--muse-ember-through-ai-gateway-shared-50"
kind = "method"
title = "Muse Ember through the AI Gateway: a shared 50/min limit, and effort low is not Haiku's effort low (haiku-swarm-poc)"
source = "2026:haiku-swarm-poc"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6192"
section = "Not done"
tags = []
supersedes = []
+++
### Muse Ember through the AI Gateway: a shared 50/min limit, and effort low is not Haiku's effort low (haiku-swarm-poc)

Two things a fan-out onto `muse-ember-1.0` hits. First, the Cloudflare AI Gateway `claude-and-friends`, which the
hub's `muse.py` routes through, rate-limits all its traffic together (Gemini included): 50 requests per fixed
minute until 2026-11-10, 200 since. Its 429 carries code 2003 and comes from Cloudflare; Meta's own headers allowed
3,000 requests and 4M tokens a minute. Three concurrent swarms stalled on it, so space request starts in the client
(`haiku-swarm-poc/gateway.py`, `_muse_slot`). Second, the same effort name buys different work: at effort low Ember
proposers spent 600 to 770 reasoning tokens a call against Haiku 5.5's 116 to 133, and Meta's prompt cache served 2
to 6% of their input against Anthropic's 63 to 68%, so Ember's cheaper cached price did not reach the bill. A
per-token price comparison across providers says little until both the reasoning length and the cache hit rate
are measured on the actual prompt shape. Ember accepts `minimal`, which `claude -p` cannot give Haiku.
