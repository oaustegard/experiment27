+++
id = "inkling-fact-forwarding--strategy-comparison-only-good-each-arm-s"
kind = "method"
title = "A strategy comparison is only as good as each arm's answer prompt; read tokens per answer lane before the registered run"
source = "2026:inkling-fact-forwarding"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:40"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
- **A strategy comparison is only as good as each arm's answer prompt; read tokens per answer lane before the registered run.** With an answer prompt that was
  developed for one arm only, 42 of 60 forwarding lanes answered in under 60 tokens with no reasoning, and that arm scored 26.7% against 80.0% for the baseline on 15
  tasks. One shared answer format (profile each candidate, then name the match, then `ANSWER:`) for every arm removed it. Check the share of lanes under a few
  tokens and the share hitting the cap on dev. (`inkling-fact-forwarding/RESULTS.md` Finding 4)
