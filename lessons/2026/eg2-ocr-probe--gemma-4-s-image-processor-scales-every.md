+++
id = "eg2-ocr-probe--gemma-4-s-image-processor-scales-every"
kind = "gotcha"
title = "Gemma 4's image processor scales every image up to fill its token budget"
source = "2026:eg2-ocr-probe"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1233"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Gemma 4's image processor scales every image up to fill its token budget.** `Gemma4ImageProcessor` resizes to
  the largest size that fits `max_soft_tokens` (280 by default), so a 768x48 text line becomes 3168x192 px (198 x 12
  patches) whatever its source resolution. To feed an image at a chosen resolution, patchify by hand: 16 px
  patches, row-major, each patch flattened as (16, 16, 3), positions (x, y), pixels in [0, 1], no normalisation.
  `eg2-ocr-probe/probe.py` `patchify()` matches the processor's `do_resize=False` path.
