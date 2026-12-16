+++
id = "gh-mcp-regex-fit--spacy-s-general-english-vectors-do-not"
kind = "gotcha"
title = "spaCy's general-English vectors do not supply domain synonymy, and the zero-lexical-overlap slice is how to prove it in one measurement"
source = "2026:gh-mcp-regex-fit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2501"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **spaCy's general-English vectors do not supply domain synonymy, and the
  zero-lexical-overlap slice is how to prove it in one measurement.** On rows
  sharing no word with any label text — where lexical routing is structurally
  blind, n=77 on one split — an IDF-weighted `en_core_web_md` vector arm scored
  **0.000**, against 0.108 on rows lexical matching can see. Vectors moved "has
  anyone approved it" from lexically unreachable to **rank 21 of 79**: findable,
  not routable. Every spaCy arm lost to a 20-line IDF schema-overlap control with
  no spaCy in the path, at **250x** the latency (8.2 ms vs 0.03 ms). What the rule
  author (an LLM, offline) supplies writing `\b(diff|patch|changeset)\b` is the fact that those name one
  concept *in this API* — not a fact about English, so no general encoder has it.
  (`gh-mcp-regex-fit/spacy_arms.py`)
