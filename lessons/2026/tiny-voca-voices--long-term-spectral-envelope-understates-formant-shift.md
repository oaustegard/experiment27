+++
id = "tiny-voca-voices--long-term-spectral-envelope-understates-formant-shift"
kind = "gotcha"
title = "A long-term spectral envelope understates a formant shift at high pitch"
source = "2026:tiny-voca-voices"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:837"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A long-term spectral envelope understates a formant shift at high pitch.** For a voice at 268 Hz, a 0.90 filter
  warp measured 0.975 from cepstrally smoothed long-term spectra, because widely spaced harmonics sample the
  envelope coarsely. Measure a warp at the filter, not from the audio. (`tiny-voca-voices` Finding 4)
