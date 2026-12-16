+++
id = "tiny-voca-voices--exploring-speaker-embedding-space-from-two-voices"
kind = "gotcha"
title = "Exploring a speaker-embedding space from two voices: cap the combined off-line distance, not each axis"
source = "2026:tiny-voca-voices"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:833"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Exploring a speaker-embedding space from two voices: cap the combined off-line distance, not each axis.** Random
  directions orthogonal to the F2–M2 line in tiny-voca stayed intelligible up to about the F2–M2 distance in total
  norm (every random voice to 1.13 clean). Past 1.15, 6 of 8 garbled words, even with every single axis at ±1 or
  less. Measure with Whisper WER on the rendered audio. (`tiny-voca-voices` Finding 1)
