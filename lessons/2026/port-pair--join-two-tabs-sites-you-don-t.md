+++
id = "port-pair--join-two-tabs-sites-you-don-t"
kind = "gotcha"
title = "To join two tabs on sites you don't control, introduce them through popups on your own origin and a SharedWorker (`port-pair/web/`)"
source = "2026:port-pair"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:780"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **To join two tabs on sites you don't control, introduce them through popups on your own origin and a
  SharedWorker (`port-pair/web/`).** Two tabs opened separately have no window handle to each other. Each tab opens
  a popup on your origin (both popups on the same one) and sends it a `MessageChannel` port with `postMessage`. The
  popups share one SharedWorker, which creates a new `MessageChannel` and hands one port to each popup, and each
  popup passes its port to its tab. Preconditions: popups allowed, and the host site's Cross-Origin-Opener-Policy
  must leave the tab its popup handle (`unsafe-none` or `same-origin-allow-popups`; `same-origin` cuts it). In a
  headless test the channel kept working after both popups closed; live sites are untested. A hidden iframe can't
  stand in for the popup, because a SharedWorker in a cross-site frame is partitioned per top-level site. Ports never
  report that the far end closed: ping across the tab-to-tab channel. A Web Lock held by each popup lets the worker
  see a popup close, but only within your origin.
