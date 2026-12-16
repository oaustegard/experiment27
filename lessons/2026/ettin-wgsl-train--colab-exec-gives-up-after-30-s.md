+++
id = "ettin-wgsl-train--colab-exec-gives-up-after-30-s"
kind = "gotcha"
title = "`colab exec` gives up after 30 s by default, but the kernel keeps running"
source = "2026:ettin-wgsl-train"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:925"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`colab exec` gives up after 30 s by default, but the kernel keeps running.** The client raised "Timeout waiting for reply" and exited 1 while the job finished normally on the L4. Pass `--timeout`, and check progress with `colab download -s NAME /content/LOG`, which works while the kernel is busy; a second `colab exec` queues behind the running cell. (`ettin-wgsl-train/run/colab_growth.py`)
