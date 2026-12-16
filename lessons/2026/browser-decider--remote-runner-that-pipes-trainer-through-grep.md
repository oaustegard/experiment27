+++
id = "browser-decider--remote-runner-that-pipes-trainer-through-grep"
kind = "gotcha"
title = "A remote runner that pipes a trainer through `grep` reports its crashes as success"
source = "2026:browser-decider"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1987"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A remote runner that pipes a trainer through `grep` reports its crashes as success.** The pipeline's exit code is
  grep's. `browser-decider`'s Colab runner logged nine CUDA out-of-memory crashes as `rc=0`. Run the command under
  `bash -o pipefail`. Two training jobs sharing one GPU is also where the OOM came from: Monad (64 layers × 1,000 tokens ×
  batch 16) took 21 of the L4's 23 GB. (`browser-decider/run/colab_arms.py`)
