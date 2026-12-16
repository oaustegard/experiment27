+++
id = "ui-sdk-preact--pages-build-skips-any-file-whose-name"
kind = "gotcha"
title = "The Pages build skips any file whose name starts with `_` or `.`, and a bundler's content hash can start with `_`"
source = "2026:ui-sdk-preact"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:884"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **The Pages build skips any file whose name starts with `_` or `.`, and a bundler's content hash can start
  with `_`.** rolldown named two of 158 chunks `_DulnfUa.js` and `__wPtCv-.js`; `_lib/pages_site.py` would have
  dropped them and every component importing them would 404. Give chunks a prefix (`chunkFileNames:
  "chunks/c-[hash].js"`). (`ui-sdk-preact/esm.mjs`)
