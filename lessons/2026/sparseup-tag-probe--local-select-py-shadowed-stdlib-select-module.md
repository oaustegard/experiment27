+++
id = "sparseup-tag-probe--local-select-py-shadowed-stdlib-select-module"
kind = "method"
title = "A local `select.py` is shadowed by the stdlib `select` module"
source = "2026:sparseup-tag-probe"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5741"
section = "Not done"
tags = []
supersedes = []
+++
### A local `select.py` is shadowed by the stdlib `select` module

`from select import micro_ap` imports CPython's built-in `select` and raises
`ImportError: cannot import name`, whatever sits in the working directory. Load
it by path with `importlib.util.spec_from_file_location`, or name the file
something the stdlib does not own. (`sparseup-tag-probe/recheck.py`)
