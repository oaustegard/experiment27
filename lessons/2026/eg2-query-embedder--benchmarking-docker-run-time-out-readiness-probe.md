+++
id = "eg2-query-embedder--benchmarking-docker-run-time-out-readiness-probe"
kind = "gotcha"
title = "Benchmarking `docker run`: time out the readiness probe and remove the container by name"
source = "2026:eg2-query-embedder"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1037"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Benchmarking `docker run`: time out the readiness probe and remove the container by name.**
  Docker's port proxy accepts the TCP connection before the server inside listens, so a `fetch`
  without a timeout hangs forever; and killing the `docker run` client leaves the container running
  and holding the port for the next rep. `AbortSignal.timeout(500)` per probe, `--name`, then
  `docker rm -f`. (`eg2-query-embedder/server/bench_cold.mjs`)
