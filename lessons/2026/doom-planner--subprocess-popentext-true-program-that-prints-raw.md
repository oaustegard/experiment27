+++
id = "doom-planner--subprocess-popentext-true-program-that-prints-raw"
kind = "gotcha"
title = "`subprocess.Popen(text=True)` on a program that prints raw bytes kills the program"
source = "2026:doom-planner"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2019"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`subprocess.Popen(text=True)` on a program that prints raw bytes kills the program.** One non-UTF-8 byte
  raises `UnicodeDecodeError` in the reading loop; the Python side dies, the pipe closes, and the child is
  killed by SIGPIPE on its next write, with no message of its own. Pass `encoding="utf-8", errors="replace"`
  (or read bytes) whenever the child is not yours. PrBoom prints such a byte on a level change.
  (`doom-planner/play.py`)
