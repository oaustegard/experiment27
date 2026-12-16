+++
id = "ettin-kernel-profile--profile-wgsl-engines-per-kernel-before-fusing"
kind = "negative"
title = "Profile WGSL engines per kernel before fusing: a Mac dispatch is ~1.5 µs (ettin-kernel-profile)"
source = "2026:ettin-kernel-profile"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4970"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### Profile WGSL engines per kernel before fusing: a Mac dispatch is ~1.5 µs (ettin-kernel-profile)

On the Mac's Apple GPU (Chrome 156, timestamp queries) an empty dispatch costs 0.9 µs and one with a read-write
binding 1.47 µs, so the Ettin-17m decider's 122 dispatches are 3% of a 6 ms decision. Each kernel timed alone
(repeated in its own pass until the pass takes 3 ms) summed to the whole graph's time within 0.5%, which shows
there are no stalls between kernels for fusion to remove. Time "drop one kernel group" arms of the real graph as
well: outputs are wrong but timing is valid, and dropping the LoRA side path gives the merged model's cost exactly.
GPU time is not page time: the same decision took 14 ms in `score()`. (`ettin-kernel-profile/web/profile_job.js`)
