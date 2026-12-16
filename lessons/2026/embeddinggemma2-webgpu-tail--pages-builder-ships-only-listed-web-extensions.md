+++
id = "embeddinggemma2-webgpu-tail--pages-builder-ships-only-listed-web-extensions"
kind = "gotcha"
title = "The Pages builder ships only listed web extensions: binary data must be `.txt`"
source = "2026:embeddinggemma2-webgpu-tail"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1273"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **The Pages builder ships only listed web extensions: binary data must be `.txt`.** `_lib/pages_site.py`
  copies html/js/css/json/images/fonts/wasm/media/.txt and silently skips `.bin`, `.f32` and the like, so
  the page gets the 404 page's bytes and fails far away ("Length out of range of buffer"). Name binary
  files `*.u8.txt` / `*.f32.txt`, check `r.ok` and the byte count before viewing the buffer, and add
  the experiment's data path to `.github/workflows/pages.yml`, whose push filter also ignores
  `.json`/`.txt`. (`embeddinggemma2-webgpu-tail/web/map.js`, hit twice)
