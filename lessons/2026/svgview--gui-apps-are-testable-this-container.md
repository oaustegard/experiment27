+++
id = "svgview--gui-apps-are-testable-this-container"
kind = "gotcha"
title = "GUI apps are testable in this container"
source = "2026:svgview"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1754"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **GUI apps are testable in this container** — `Xvfb` is preinstalled, and
  `apt-get install -y xdotool libxkbcommon-x11-0` covers the rest. `winit` (and
  anything else on X11) panics with "Library libxkbcommon-x11.so could not be
  loaded" until that package is present; it is a missing runtime dependency, not
  a code bug. (`svgview/`)
