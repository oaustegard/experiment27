+++
id = "room-drum--gpu-bridge-send-unpushed-module-job-input"
kind = "gotcha"
title = "GPU Bridge: send an unpushed module as a job input and import it from a Blob URL"
source = "2026:room-drum"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1224"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **GPU Bridge: send an unpushed module as a job input and import it from a Blob URL.**
  `import(URL.createObjectURL(new Blob([src], {type: "text/javascript"})))` works in the bridge's
  Worker, so a kernel can be timed on real hardware before it is committed, with no jsDelivr delay
  or flake. Pass the source in the `meta` JSON input. (`room-drum/bench/job.js`)
