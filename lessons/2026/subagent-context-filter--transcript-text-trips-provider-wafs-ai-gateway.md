+++
id = "subagent-context-filter--transcript-text-trips-provider-wafs-ai-gateway"
kind = "method"
title = "Transcript text trips provider WAFs; the AI Gateway reports it as a 402"
source = "2026:subagent-context-filter"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5813"
section = "Not done"
tags = []
supersedes = []
+++
### Transcript text trips provider WAFs; the AI Gateway reports it as a 402

Sending chunks of Claude Code session transcripts to Jev through the Cloudflare
AI Gateway, one condensed window failed on every retry with `HTTP 402
{"message": "Payment error from model using BYOK: <!DOCTYPE html>..."}`. The
wrapped page is the provider's Cloudflare "Sorry, you have been blocked" (title
"Attention Required!"): its edge WAF rejected the request bytes. Deterministic
for the same bytes, so backoff never helps; the same chunks clipped differently
passed. Detect it by the body text, not the status code, and bisect the batch
until the offending item is isolated (13 calls to isolate one of 40 chunks).
Transcripts are full of shell commands, curl lines and file paths that read as
attack payloads. (`subagent-context-filter/RESULTS.md`)
