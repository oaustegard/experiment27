+++
id = "port-pair--sharedworker-dies-last-window-unless-created-extendedlifetim"
kind = "gotcha"
title = "A SharedWorker dies with its last window unless created with `{ extendedLifetime: true }` (Chromium 148+)"
source = "2026:port-pair"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:790"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A SharedWorker dies with its last window unless created with `{ extendedLifetime: true }` (Chromium 148+).**
  Measured in headless Chromium 158 (`port-pair`): without the option, a worker's state was gone 3 s after its only
  page closed. With it, the worker kept its state through gaps of 3, 20, 45 and 90 s with no page open, and was gone
  at 300 s and 600 s. Good enough to let a popup hand a port to a worker and close at once, if the next client
  arrives within about 90 s.
