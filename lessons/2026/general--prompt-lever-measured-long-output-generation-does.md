+++
id = "general--prompt-lever-measured-long-output-generation-does"
kind = "gotcha"
title = "A prompt lever measured on long-output generation does not transfer to agentic repair work"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4002"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **A prompt lever measured on long-output generation does not transfer to agentic repair
  work.** The concision instruction that cut Sonnet output 37% on spec-dense module
  generation cut it 2.9% on seeded-bug repair, with no quality change either way. A bug fix
  emits a small patch and a paragraph; there is little deliberation to cut. Before carrying
  a measured prompt lever to a new task family, check that the output shape it acted on is
  still the output shape you have.
