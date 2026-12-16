+++
id = "general--chrome-refuses-chrome-debugger-chrome-tabs-extension"
kind = "gotcha"
title = "Chrome refuses `chrome.debugger` on `chrome://` tabs, an extension's New Tab override included, and auto-attach pulls in the extension's own worker"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:748"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Chrome refuses `chrome.debugger` on `chrome://` tabs, an extension's New Tab override included, and auto-attach
  pulls in the extension's own worker.** A navigation from a `chrome://` tab sends its first request before
  interception can start. Chrome reports an overridden New Tab page as `chrome://newtab/`, so the override must
  `location.replace()` to a second extension page, which keeps its `chrome-extension://` address and can be attached.
  With `Target.setAutoAttach`, a tab showing an extension page lists that extension's service worker as a child
  target; enable `Fetch` on it and the worker's own probes pause, so skip and detach children whose URL is the
  extension's origin. (`oaustegard/browser-extensions` `pqc-inspector`)
