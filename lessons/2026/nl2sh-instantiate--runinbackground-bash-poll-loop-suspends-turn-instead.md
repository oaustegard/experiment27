+++
id = "nl2sh-instantiate--runinbackground-bash-poll-loop-suspends-turn-instead"
kind = "gotcha"
title = "A `run_in_background` Bash poll loop suspends the turn instead of freeing it, and a reclaimed container takes every uncommitted result with it"
source = "2026:nl2sh-instantiate"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1802"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A `run_in_background` Bash poll loop suspends the turn instead of freeing
  it, and a reclaimed container takes every uncommitted result with it.** The
  session that produced `nl2sh-instantiate` finished the whole grid, then
  issued `until grep -q DONE …; do sleep 20; done` with `run_in_background:
  true` to wait for the last job. It never woke: seven user messages went
  unanswered over nine hours and the container was reclaimed with the scripts,
  both fine-tuned checkpoints and every `results_*.json` uncommitted. The
  scripts were recoverable from the transcript and re-ran to identical numbers
  (0.427 routing, exactly), the checkpoints were not. Two rules follow:
  **detach long jobs with `nohup` and poll them with short foreground checks**,
  and **commit each artifact as it lands**, not at the end of the pipeline.
  (`nl2sh-instantiate/RESULTS.md`)
