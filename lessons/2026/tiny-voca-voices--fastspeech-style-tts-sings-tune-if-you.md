+++
id = "tiny-voca-voices--fastspeech-style-tts-sings-tune-if-you"
kind = "gotcha"
title = "A FastSpeech-style TTS sings in tune if you override its durations and its pitch track"
source = "2026:tiny-voca-voices"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:843"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A FastSpeech-style TTS sings in tune if you override its durations and its pitch track.** Expose
  per-token frames and per-frame F0 as graph inputs (with "use the prediction" sentinels so speech is unchanged),
  run the model once for predicted durations, give consonants their predicted length capped near 75 ms and vowels
  the rest of each note. tiny-voca, trained only on speech, hit a median note error under 1 cent, and Whisper still
  transcribed the sung lyrics exactly. Keep feeding the overridden pitch to the decoder's prosody conditioning so the
  envelope follows it. (`tiny-voca-voices` Finding 3)
