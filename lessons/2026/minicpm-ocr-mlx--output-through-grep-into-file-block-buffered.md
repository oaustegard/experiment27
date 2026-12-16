+++
id = "minicpm-ocr-mlx--output-through-grep-into-file-block-buffered"
kind = "gotcha"
title = "Output through `grep` into a file is block-buffered, so a finished stage looks hung"
source = "2026:minicpm-ocr-mlx"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1003"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Output through `grep` into a file is block-buffered, so a finished stage looks hung.** A sweep
  piped through `grep -v` showed nothing for 50 minutes while three of five models had finished;
  it was killed. Use `python -u` and `grep --line-buffered`, and write per-unit result files.
  (`minicpm-ocr-mlx/ERRORS.md` #4)
