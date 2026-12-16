+++
id = "atproto-pad-login--headless-chromium-tls-1-3-gets-rst"
kind = "gotcha"
title = "Headless Chromium TLS 1.3 gets RST by the egress proxy"
source = "2026:atproto-pad-login"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1745"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Headless Chromium TLS 1.3 gets RST by the egress proxy.** Launch with
  `--ssl-version-max=tls1.2` and manually load the proxy CA into the NSS DB
  (`certutil -A ... /root/.ccr/agent-proxy-ca.crt`) despite docs claiming it is
  pre-provisioned. (`atproto-pad-login/RESULTS.md`)
