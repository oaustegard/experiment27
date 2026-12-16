+++
id = "general--chrome-extension-can-read-connection-s-tls"
kind = "gotcha"
title = "A Chrome extension can read a connection's TLS key-exchange group through `chrome.debugger`, but only from a response, so deciding a request before it is sent needs a separate probe"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:739"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A Chrome extension can read a connection's TLS key-exchange group through `chrome.debugger`, but only from a
  response, so deciding a request before it is sent needs a separate probe.** `Network.responseReceived` carries
  `securityDetails.keyExchangeGroup` (`X25519MLKEM768`, `X25519`); a response paused by `Fetch` interception emits it
  only after `Fetch.continueRequest`. Pause requests at the Request stage instead and probe the origin from the
  extension's service worker: the worker can attach `chrome.debugger` to its own target (find it in `getTargets` by
  URL), `Network.enable` there, and send a cookie-less `fetch`, whose `Network.responseReceived` carries the TLS
  details. Probing from inside the page does not work, because the page's CSP blocks the fetch even from an isolated
  world with universal access. For local tests, Node 22 linked against OpenSSL 3.5 serves
  `ecdhCurve: 'X25519MLKEM768'`. (`oaustegard/browser-extensions` `pqc-inspector`)
