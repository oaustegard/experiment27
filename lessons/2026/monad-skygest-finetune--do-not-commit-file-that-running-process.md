+++
id = "monad-skygest-finetune--do-not-commit-file-that-running-process"
kind = "gotcha"
title = "Do not commit a file that a running process is still appending to"
source = "2026:monad-skygest-finetune"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1959"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Do not commit a file that a running process is still appending to.** An eval wrote rows to
  `runs/x.jsonl` while a commit loop ran `git add`, then `git fetch && git rebase`; the rebase rewrote the
  working-tree file, the eval kept writing to the replaced inode, and all 135 rows were lost with no error.
  Write `x.jsonl.part`, gitignore `*.part`, and rename when the set completes. (`monad-skygest-finetune/evalgen.py`)
