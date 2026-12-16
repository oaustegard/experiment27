+++
id = "modal-relay--no-grpc-client-works-from-claude-code"
kind = "gotcha"
title = "No gRPC client works from a Claude Code on the Web session: the proxy carries no HTTP/2"
source = "2026:modal-relay"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:722"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **No gRPC client works from a Claude Code on the Web session: the proxy carries no HTTP/2.** Through the
  session proxy, a TLS handshake offering `h2` negotiates no ALPN protocol, so a gRPC client's calls die with
  `Connection lost` (Modal: `StreamTerminatedError`), and gRPC-Web or gRPC-over-HTTP/1.1 from curl gets envoy's
  `upstream connect error ... remote reset`. A credential the proxy would inject for the API host never gets used.
  Run the client somewhere with ordinary egress and front it over HTTP/1.1: a Cloudflare Container behind a Worker
  works, with the caller's credential passed per request. (`modal-relay`)
