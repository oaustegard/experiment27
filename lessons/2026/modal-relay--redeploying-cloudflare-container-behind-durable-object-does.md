+++
id = "modal-relay--redeploying-cloudflare-container-behind-durable-object-does"
kind = "gotcha"
title = "Redeploying a Cloudflare Container behind a Durable Object does not cleanly switch the running container"
source = "2026:modal-relay"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:735"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Redeploying a Cloudflare Container behind a Durable Object does not cleanly switch the running container.**
  The rollout reports 100% updated within seconds, yet the next requests can still reach the old image until the
  container's `sleepAfter` idle timeout, and a request in flight at the switch can get SIGTERM. Deploy when idle and
  check the new version answers (a field only it returns) before testing it. (`modal-relay`)
