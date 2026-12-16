+++
id = "formant-whistle--sine-wave-speech-measures-which-parts-voice"
kind = "gotcha"
title = "Sine-wave speech measures which parts of a voice carry the words"
source = "2026:formant-whistle"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4334"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Sine-wave speech measures which parts of a voice carry the words.** Track F1–F3 with Praat (parselmouth
  `to_formant_burg`, 5 ms step) and drive one continuous-phase sine per formant, its amplitude the spectral peak
  within ±150 Hz of the formant. On 40 tiny-voca TTS utterances (318 words), Whisper small.en got 99% of words from
  the speech, 77% from the three tones, 59% from F1 + F2, 20% from F2 + F3 and nearly none from any single tone.
  The band below 1 kHz carries the most: the voice's harmonics there (phase-locked multiples of F0) plus the F2 and
  F3 tones gave 89%. Remez et al. 1981 found the same ranking in untrained human listeners, single tones near zero
  and three tones mostly understood. Use Whisper as a screen that comes before a listening panel. Spell
  out numbers before scoring: Whisper writes "50" for "fifty". (`formant-whistle` Findings 1–2)
