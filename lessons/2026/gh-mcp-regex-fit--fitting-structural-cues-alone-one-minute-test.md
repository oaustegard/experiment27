+++
id = "gh-mcp-regex-fit--fitting-structural-cues-alone-one-minute-test"
kind = "gotcha"
title = "Fitting on structural cues alone is a one-minute test of whether a catalogue will take a regex router at all"
source = "2026:gh-mcp-regex-fit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2414"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Fitting on structural cues alone is a one-minute test of whether a catalogue
  will take a regex router at all.** Inducing a decision list from the 23
  structural cues with no lexical features covered **4.9%** of training rows on
  the GitHub MCP catalogue and scored 0.029/0.013 held-out, against a Bluesky
  catalogue where the same layer did most of the work. The diagnostic is in the
  schemas: `owner` and `repo` appear in **40 of 50** GitHub tools, so the
  dominant cue discriminates nothing, while `pullNumber`, `path`, `sha` and
  `run_id` reach 8, 5, 4 and 2 tools. Run the cues-only fit before committing to
  a routing design — it distinguishes "signposted by argument shape" from
  "distinguished by intent" quantitatively rather than by eye.
  (`gh-mcp-regex-fit/fit.py --vocab cues`)
