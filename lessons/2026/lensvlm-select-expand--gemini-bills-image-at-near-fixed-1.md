+++
id = "lensvlm-select-expand--gemini-bills-image-at-near-fixed-1"
kind = "gotcha"
title = "Gemini bills an image at a near-fixed ~1,090 tokens whatever its pixel size; Claude and Muse bill by area"
source = "2026:lensvlm-select-expand"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1480"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Gemini bills an image at a near-fixed ~1,090 tokens whatever its pixel
  size; Claude and Muse bill by area.** Three contact sheets that Claude's
  `ceil(W/28) * ceil(H/28)` prices at 1,596/801/521 tokens came back from
  gemini-3.8-flash (default media resolution, via the CF gateway) as
  1,087/1,102/1,073 image tokens, while Muse Spark's input tokens tracked the
  pixels. So "compress by shrinking the image" is a per-model claim: for Gemini
  it saves nothing below the budget, and a comparison across models at "equal
  compression" needs each model's own reported image tokens.
  (`lensvlm-select-expand/RESULTS.md` Finding 6)
