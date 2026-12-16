+++
id = "dc-mall-timelapse--no-apt-ffmpeg"
kind = "gotcha"
title = "No apt ffmpeg"
source = "2026:dc-mall-timelapse"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1742"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **No apt ffmpeg.** `pip install imageio-ffmpeg` →
  `imageio_ffmpeg.get_ffmpeg_exe()` ships a static ffmpeg 7.0.2.
  (`dc-mall-timelapse/RESULTS.md`)
