+++
id = "wgsl-image-diffusion--pkill-f-python-u-train-py-does"
kind = "gotcha"
title = "`pkill -f 'python -u train.py'` does not match a process started as `python3 -u train.py`"
source = "2026:wgsl-image-diffusion"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2108"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **`pkill -f 'python -u train.py'` does not match a process started as `python3 -u train.py`.** A
  restart that relied on it left the old Colab training run alive beside the new one, at half speed and
  writing into the same run directory. Kill by PID from `ps`, and check `ps` before relaunching.
  (`wgsl-image-diffusion/ERRORS.md` #1)
