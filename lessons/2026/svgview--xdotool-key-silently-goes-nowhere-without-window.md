+++
id = "svgview--xdotool-key-silently-goes-nowhere-without-window"
kind = "gotcha"
title = "`xdotool key` silently goes nowhere without a window manager"
source = "2026:svgview"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1764"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`xdotool key` silently goes nowhere without a window manager.** Xvfb alone
  assigns no input focus, so every keystroke lands on the root window and the
  app under test never sees it. Fix: `xdotool windowfocus $(xdotool search
  --name <title> | head -1)` before sending keys. This cost a full round of
  green-but-meaningless test results — see the next entry. (`svgview/`)
