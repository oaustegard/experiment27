+++
id = "kokoro-web--public-r2-bucket-serves-pre-compressed-files"
kind = "gotcha"
title = "The public R2 bucket serves pre-compressed files: upload with `Content-Encoding: br`"
source = "2026:kokoro-web"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:777"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **The public R2 bucket serves pre-compressed files: upload with `Content-Encoding: br`.** It answers with that
  header and CORS for austegard.com, and browsers decode it (`kokoro-web/upload_r2.py`). Files over GitHub's 100 MB
  limit can live there.
