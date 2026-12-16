+++
id = "decider-lora-creator--gpu-bridge-cannot-tell-iphone-from-mac"
kind = "gotcha"
title = "The GPU bridge cannot tell an iPhone from a Mac by its adapter, and its worker caches a failed module import"
source = "2026:decider-lora-creator"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1944"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **The GPU bridge cannot tell an iPhone from a Mac by its adapter, and its worker caches a failed
  module import.** WebGPU reports every Apple GPU as `apple apple apple`; a 2026-10-26 run read as Mac
  timing was an iPhone (5–16× slower). Bridge page v6 writes `device` and `ua` into each
  `result.json`: name the device next to any number. Separately, a dynamic `import()` that failed once
  (a transient jsDelivr 403) fails again for the same URL in the persistent worker; resubmit at another
  commit sha with the same code, or the same commit under a short sha (`@1b0dc82f300`). A plain `fetch`
  that got that 403 kept getting it from the Mac for minutes after curl saw 200, so read data files from a
  sha the CDN already served. Cheapest prevention: before submitting a job at a fresh sha, curl every module it imports
  at that sha until each returns 200 (a cold sha 403s one file in a few for up to a minute); after that, two timed-out
  jobs in a row stopped happening (`trm-doom`, 2026-10-30). (`moederncolbert-bench/RESULTS.md` log round 2, `eg2-wgsl-engine/RESULTS.md`
  log round 4)
  A job that fetches many data files at once (seven spikes, 14 files) drew jsDelivr 403s on several of them on
  two tries; reading the data from `raw.githubusercontent.com/<owner>/<repo>/<sha>/` (CORS `*`) worked first time. Keep
  module imports on jsDelivr, since raw serves JS as text/plain. (`decider-lora-creator/RESULTS.md` log round 6)
