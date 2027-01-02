+++
id = "hardin-census--cut-off-stragglers-in-synchronous-swarm-rounds"
kind = "gotcha"
title = "A few slow calls delay every round of a swarm that checks its answers together"
applies_when = "You run a swarm in rounds, one headless call per open item, and check all the answers in one cloud job"
source = "2027-01/hardin-census"
tags = ["swarm", "haiku", "claude-p", "modal"]
supersedes = []
+++
The task was to write one small program for each of 1,297 families of integer sequences. Each round sent one
Haiku call per unsolved family, 40 at a time, and then one Modal job checked every answer. The check waits for
the slowest call. In round 2, 95% of the 449 calls had ended 454 s after the start
of the round, and the last one ended after 782 s. In round 3, three calls ran into the time limit of 420 s
per call. The runner started each of them again, up to five times.

- Start the check once all but a few percent of the calls have answered. The next round asks the rest again.
- Leave a call that timed out for the next round.
- Stop after two or three rounds: rounds 1 and 2 solved 1,086 families, rounds 3 and 4 only 67.
