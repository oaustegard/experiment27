+++
id = "eg2-query-embedder--cloudflare-container-s-durable-object-keeps-old"
kind = "gotcha"
title = "A Cloudflare Container's Durable Object keeps its old code while the container runs"
source = "2026:eg2-query-embedder"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1013"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A Cloudflare Container's Durable Object keeps its old code while the container runs.** A Worker
  deploy updates the Worker, but the Durable Object instance that owns a live container keeps
  executing the class it started with: new RPC methods fail with "The RPC receiver does not
  implement the method", overridden methods are not called, and class fields such as `envVars` and
  `sleepAfter` stay at their old values. Stop or `destroy()` the container to get the new code.
  (`eg2-query-embedder/RESULTS.md`, finding 9)
