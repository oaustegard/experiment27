+++
id = "aeyu-demo-reel--tts-timed-voiceover-generate-3-takes-per"
kind = "gotcha"
title = "TTS for a timed voiceover: generate 3 takes per line and pick by faster-whisper WER, then check pace"
source = "2026:aeyu-demo-reel"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:977"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **TTS for a timed voiceover: generate 3 takes per line and pick by faster-whisper WER, then
  check pace.** Both Gemini 3.8 Flash TTS and OmniVoice turned "Year bests" into "your best".
  Unpaced OmniVoice averaged 211 wpm, which its `duration=` argument fixed. A coined brand name
  was said two ways in one reel until it was recorded once and spliced into every line.
  OmniVoice runs on CPU here in the jail at about 17–36× real time and takes CMU phonemes inline
  (`[EY1 Y UW0]`). faster-whisper 1.2.1 with this container's PyAV fails on a file path, so pass a
  16 kHz float array. (`aeyu-demo-reel/README.md` "Voiceover"; skill `making-remotion-videos`
  `references/narration.md`)
