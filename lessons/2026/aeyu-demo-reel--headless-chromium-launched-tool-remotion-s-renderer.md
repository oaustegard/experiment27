+++
id = "aeyu-demo-reel--headless-chromium-launched-tool-remotion-s-renderer"
kind = "gotcha"
title = "Headless Chromium launched by a tool (Remotion's renderer) does not trust the egress proxy's CA, though curl and Playwright's own launches reach the same hosts"
source = "2026:aeyu-demo-reel"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:985"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Headless Chromium launched by a tool (Remotion's renderer) does not trust the egress proxy's
  CA, though curl and Playwright's own launches reach the same hosts.** Every Remotion still failed
  with `ERR_CERT_AUTHORITY_INVALID` on fonts.gstatic.com, then `TypeError: Failed to fetch`.
  Download anything the page fetches over HTTPS (fonts, images) into the project and load it
  locally. (`aeyu-demo-reel/README.md`; skill `making-remotion-videos`)
