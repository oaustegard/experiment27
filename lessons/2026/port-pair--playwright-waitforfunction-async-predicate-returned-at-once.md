+++
id = "port-pair--playwright-waitforfunction-async-predicate-returned-at-once"
kind = "gotcha"
title = "Playwright `waitForFunction` with an `async` predicate returned at once"
source = "2026:port-pair"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:802"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Playwright `waitForFunction` with an `async` predicate returned at once** (port-pair test). It reported success
  before the condition held, so the predicate's Promise was evidently treated as a truthy value. Use a synchronous
  predicate.
