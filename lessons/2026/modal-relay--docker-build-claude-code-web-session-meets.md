+++
id = "modal-relay--docker-build-claude-code-web-session-meets"
kind = "gotcha"
title = "`docker build` in a Claude Code on the Web session meets the proxy's TLS certificate"
source = "2026:modal-relay"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:728"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`docker build` in a Claude Code on the Web session meets the proxy's TLS certificate**, so `pip` or `npm`
  inside the build fails verification. Pass `/root/.ccr/ca-bundle.crt` as a build secret
  (`docker build --network host --secret id=ca,src=/root/.ccr/ca-bundle.crt`, read with
  `RUN --mount=type=secret,id=ca`), which keeps it out of the image. `dockerd` is installed but not running;
  start it as a background task. (`modal-relay`)
