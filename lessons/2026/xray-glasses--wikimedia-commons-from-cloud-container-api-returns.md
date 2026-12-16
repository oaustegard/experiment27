+++
id = "xray-glasses--wikimedia-commons-from-cloud-container-api-returns"
kind = "gotcha"
title = "Wikimedia Commons from a cloud container: the API returns 429; `Special:FilePath` works, slowly"
source = "2026:xray-glasses"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2299"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Wikimedia Commons from a cloud container: the API returns 429; `Special:FilePath` works, slowly.**
  `commons.wikimedia.org/w/api.php` and `upload.wikimedia.org` thumbnails returned 429 after a few calls.
  `https://commons.wikimedia.org/wiki/Special:FilePath/<title>?width=800` served images but 429s bursts:
  space the requests out and retry with backoff. (`xray-glasses/test/facing-signals.py`)
