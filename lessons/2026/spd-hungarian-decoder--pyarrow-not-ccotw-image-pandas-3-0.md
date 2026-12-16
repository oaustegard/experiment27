+++
id = "spd-hungarian-decoder--pyarrow-not-ccotw-image-pandas-3-0"
kind = "gotcha"
title = "`pyarrow` is not in the CCotw image and pandas 3.0.5 needs it for parquet"
source = "2026:spd-hungarian-decoder"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1815"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`pyarrow` is not in the CCotw image and pandas 3.0.5 needs it for parquet.**
  `pip install --break-system-packages pyarrow` (25.0.1, a few seconds). Every
  HuggingFace dataset that ships `.parquet` hits this on the first read.
  (`spd-hungarian-decoder/prep_data.py`)
