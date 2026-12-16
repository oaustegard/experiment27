+++
id = "paper-drum--hearing-taps-while-page-plays-sound-cancel"
kind = "gotcha"
title = "Hearing taps while the page plays sound: cancel your own playback with NLMS on the exact output"
source = "2026:paper-drum"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2257"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Hearing taps while the page plays sound: cancel your own playback with NLMS on the exact output.** One
  AudioWorklet that both plays and listens has the true reference. A 120 ms NLMS filter at 16 kHz, adapting only
  while something plays and frozen 30 ms after each onset, trained by a 0.6 s noise burst at start, kept tap recall at
  48/51 with the drum's echo up to -2 dBFS (22/53 with an energy detector alone), in a closed-loop sim with a soft
  clipper standing in for speaker distortion. Onsets: 2 ms energy over a 250 ms baseline that only sees
  min(fast, 4 x base), so a decaying ring never triggers. Costs ~14% of a core in V8. Browser echo cancelling, noise
  suppression and AGC were left off as speech-tuned (not measured on taps). Real hardware untested. (`paper-drum/web/taps.js`)
