+++
id = "gliner-browser--pkill-f-pattern-matches-own-command-line"
kind = "gotcha"
title = "`pkill -f '<pattern>'` matches its own command line and kills itself"
source = "2026:gliner-browser"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1552"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`pkill -f '<pattern>'` matches its own command line and kills itself**,
  returning non-zero and aborting the rest of a compound shell command — so a
  "kill the old run, start the new one" one-liner silently never starts the new
  one, and the next poll reads a stale log as if it were fresh. Use
  `pgrep -f '<narrower pattern>' | xargs -r kill`. Related: `setsid`-detached
  jobs in this container do not reliably survive the tool call that launched
  them; two multi-minute fine-tunes died mid-compile with no exit line. Use the
  harness's own `run_in_background` for anything longer than a tool call.
  (`needle-bsky/ERRORS.md` #3) Bracketing one character of the pattern also works, inside `bash -c` too:
  `pkill -f 'run/[t]rain.py'` matches `run/train.py` and not its own command line, which holds `[t]`.
  (`gliner-browser/run/colab_restart.py`)
