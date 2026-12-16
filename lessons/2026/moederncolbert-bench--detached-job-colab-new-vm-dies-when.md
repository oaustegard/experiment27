+++
id = "moederncolbert-bench--detached-job-colab-new-vm-dies-when"
kind = "gotcha"
title = "A detached job on a `colab new` VM dies when the session goes untouched"
source = "2026:moederncolbert-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1007"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A detached job on a `colab new` VM dies when the session goes untouched.** A training run
  launched with `nohup` from `colab exec` was lost (`colab exec` returned "appears to be lost (404/401)",
  `colab sessions` empty) after 24 minutes without a `colab exec`; 10-minute gaps survived. Run a
  local `Bash run_in_background` loop that calls `colab exec` and `colab download`s the results every
  few minutes, so the VM stays assigned and a loss costs only the last interval.
  (`moederncolbert-bench/RESULTS.md`, round 3)
