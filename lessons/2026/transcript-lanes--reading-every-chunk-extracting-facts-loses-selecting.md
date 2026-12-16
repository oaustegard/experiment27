+++
id = "transcript-lanes--reading-every-chunk-extracting-facts-loses-selecting"
kind = "gotcha"
title = "Reading every chunk and extracting facts loses to selecting chunks, even with Haiku reading"
source = "2026:transcript-lanes"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1436"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Reading every chunk and extracting facts loses to selecting chunks, even with Haiku reading.** On 60 fact
  tasks over 19 transcripts (21K-534K tokens), a map step that extracts quoted facts per section, then caps the
  summary at 1,500 tokens for the worker, found 182 of 232 facts with Haiku 5.5 on 60K-token sections, 167 on
  6K sections, and 139 with local Inkling on 6K; Jev-selected 10K-token context found 217. The loss is in
  extraction (190 facts ever reached a verified Haiku item). Use big sections (under 100K, Haiku's price tier):
  fewer calls, fewer split facts, more found. Reach for the map only when the worker's input must be a few
  hundred tokens; it cost $0.77 of Haiku for all 60 tasks. (`transcript-lanes/RESULTS.md`)
