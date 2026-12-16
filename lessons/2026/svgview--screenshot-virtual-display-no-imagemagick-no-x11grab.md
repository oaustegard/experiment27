+++
id = "svgview--screenshot-virtual-display-no-imagemagick-no-x11grab"
kind = "gotcha"
title = "Screenshot a virtual display with no ImageMagick and no x11grab"
source = "2026:svgview"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1759"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Screenshot a virtual display with no ImageMagick and no x11grab**: start
  `Xvfb :99 -screen 0 WxHx24 -fbdir /some/dir` and it continuously dumps the
  framebuffer to `/some/dir/Xvfb_screen0` in XWD format. ~60 lines of `struct` +
  `zlib` converts XWD to PNG with no dependencies —
  `svgview/assets/xwd2png.py` is standalone and copyable.
