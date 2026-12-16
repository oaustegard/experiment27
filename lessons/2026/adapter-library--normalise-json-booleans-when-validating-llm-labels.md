+++
id = "adapter-library--normalise-json-booleans-when-validating-llm-labels"
kind = "gotcha"
title = "Normalise JSON booleans when validating LLM labels against string option keys"
source = "2026:adapter-library"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2176"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Normalise JSON booleans when validating LLM labels against string option keys.** Asked for "true"/"false"
  option keys, Sonnet (`claude -p`) sometimes answered with JSON `true`, which `str()` turns into "True": a
  third of 3,040 items failed validation silently and stayed unlabelled across two resumed runs. Map bools
  to "true"/"false" before checking. (`adapter-library/run/everyday_data.py`)
