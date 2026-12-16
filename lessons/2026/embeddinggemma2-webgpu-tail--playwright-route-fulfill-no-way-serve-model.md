+++
id = "embeddinggemma2-webgpu-tail--playwright-route-fulfill-no-way-serve-model"
kind = "gotcha"
title = "Playwright `route.fulfill` is no way to serve a model"
source = "2026:embeddinggemma2-webgpu-tail"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1267"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Playwright `route.fulfill` is no way to serve a model.** With `path=` it infers the content type
  from the file name and overrides your header, so an extensionless cache file served as an ES module
  fails the strict MIME check; with `body=` a 174 MB weights file killed the browser. Serve large files
  from the local http.server and point the page at them; route only small CDN scripts (`body=`,
  `content_type=`, `access-control-allow-origin: *`). Chromium here also has no route to the egress
  proxy, so CDN requests have to be answered by the driver. (`embeddinggemma2-webgpu-tail/run/run_demo.py`)
