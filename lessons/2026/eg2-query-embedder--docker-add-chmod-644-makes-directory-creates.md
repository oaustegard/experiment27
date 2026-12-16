+++
id = "eg2-query-embedder--docker-add-chmod-644-makes-directory-creates"
kind = "gotcha"
title = "Docker `ADD --chmod=644` makes the directory it creates unenterable"
source = "2026:eg2-query-embedder"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1026"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Docker `ADD --chmod=644` makes the directory it creates unenterable.** The mode also applies to
  the parent directory ADD creates (`drw-r--r--`), so a non-root `USER` gets EACCES on every file in
  it. Use 755, and run any build-time check *after* `USER`, or a root-run check passes an image that
  cannot read its own files. (`eg2-query-embedder/server/Dockerfile`)
