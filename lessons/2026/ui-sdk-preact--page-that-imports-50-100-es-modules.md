+++
id = "ui-sdk-preact--page-that-imports-50-100-es-modules"
kind = "gotcha"
title = "A page that imports 50 to 100 ES modules from austegard.com can fail on one transient 503"
source = "2026:ui-sdk-preact"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:900"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A page that imports 50 to 100 ES modules from austegard.com can fail on one transient 503.** Fetching all 401
  files of the ui-sdk showcase from the live site returned one 503 (200 on three retries); a component page then
  imported 50 to 100 modules, and one failure rejects the whole dynamic import ("Importing a module script failed" in
  Safari, which was the first report from Oskar's device). Bundle shared code into a few chunks, and on a failed
  import reload once: a browser keeps a failed module fetch for the life of the page, so retrying the import in place
  does not refetch. (`ui-sdk-preact/showcase/build.mjs`, `app.jsx`)
