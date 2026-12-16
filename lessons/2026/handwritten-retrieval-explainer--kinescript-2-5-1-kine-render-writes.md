+++
id = "handwritten-retrieval-explainer--kinescript-2-5-1-kine-render-writes"
kind = "gotcha"
title = "Kinescript 2.5.1: `kine render` writes the video, then fails with `[Errno 36] File name too long` when a scene string is over 255 bytes and contains `.`, `/` or `\\`, which in practice means a long narration line with a full stop"
source = "2026:handwritten-retrieval-explainer"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:818"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Kinescript 2.5.1: `kine render` writes the video, then fails with `[Errno 36] File name too long` when a scene
  string is over 255 bytes and contains `.`, `/` or `\`, which in practice means a long narration line with a full
  stop.** The render receipt (`kinescript/receipt.py`, `inputs`) checks such strings as possible file paths. Pass
  `--no-receipt`, or keep each narration line under 255 bytes. (`handwritten-retrieval-explainer`)
