+++
id = "browser-decider--pages-yml-here-only-runs-listed-file"
kind = "gotcha"
title = "`pages.yml` here only runs for listed file types, so a push that changes only a page's model files (`.bin`, `.json`) does not deploy"
source = "2026:browser-decider"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2007"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`pages.yml` here only runs for listed file types, so a push that changes only a page's model files
  (`.bin`, `.json`) does not deploy.** The page kept serving the old weights. Dispatch the workflow
  (`POST /repos/oaustegard/experiments/actions/workflows/pages.yml/dispatches`, `{"ref": "main"}`) and
  check the live file afterwards. (`browser-decider`, 2026-11-06)
