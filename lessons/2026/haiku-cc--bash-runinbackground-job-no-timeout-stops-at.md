+++
id = "haiku-cc--bash-runinbackground-job-no-timeout-stops-at"
kind = "gotcha"
title = "A Bash `run_in_background` job with no `timeout` stops at 30 minutes; the maximum is 2 hours"
source = "2026:haiku-cc"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1508"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A Bash `run_in_background` job with no `timeout` stops at 30 minutes; the maximum is 2
  hours.** Pass `timeout: 7200000` for long loops and make the loop resumable, so a
  check-in can relaunch it where it stopped. (`haiku-cc/RESULTS.md` Finding 12)
