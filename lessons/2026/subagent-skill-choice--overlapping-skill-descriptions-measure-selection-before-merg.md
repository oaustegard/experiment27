+++
id = "subagent-skill-choice--overlapping-skill-descriptions-measure-selection-before-merg"
kind = "method"
title = "Overlapping skill descriptions: measure selection before merging skills"
source = "2026:subagent-skill-choice"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6073"
section = "Not done"
tags = []
supersedes = []
+++
### Overlapping skill descriptions: measure selection before merging skills

`subagent-skill-choice` — four skills claim parallel-subagent work. Haiku,
Sonnet and Opus 5.5, shown all 103 descriptions, picked the right one for 173
of 174 requests, vague ones included; shown names only, 55–85%.
- **Test the catalogue the model actually sees.** An embedding confusability
  check ranked `agent-routing` and `flowing` above `dispatching-subagents` on two
  of its own five queries; models reading the full descriptions made one such
  error in 174 picks. Before merging or renaming skills for
  crowding, run the selection test: forced choice over the full catalogue,
  requests generated from each skill's body (not its description), several models.
- **Names are what people route by.** The names-only arm stands in for a person
  scanning a skill list, and it is where the crowding shows. Put the
  disambiguation in human-facing docs. (`subagent-skill-choice/RESULTS.md`)
