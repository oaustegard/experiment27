+++
id = "eg2-query-embedder--docker-build-here-cannot-reach-npm-unless"
kind = "gotcha"
title = "`docker build` here cannot reach npm unless you pass the proxy in"
source = "2026:eg2-query-embedder"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1030"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`docker build` here cannot reach npm unless you pass the proxy in.** `--network host --build-arg
  HTTPS_PROXY="$HTTPS_PROXY"` plus the CA as a build secret
  (`--secret id=ca,src=/root/.ccr/ca-bundle.crt`, then `RUN --mount=type=secret,id=ca,target=/tmp/ca.crt
  NODE_EXTRA_CA_CERTS=/tmp/ca.crt npm_config_cafile=/tmp/ca.crt npm ci`); without it npm dies with
  "Exit handler never called!". `wrangler deploy` runs a plain build and hits the same wall: build
  locally, `wrangler containers push`, point `image` at the registry ref. `dockerd` is installed but not
  running; start it yourself. (`eg2-query-embedder/README.md`)
