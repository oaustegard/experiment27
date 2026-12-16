+++
id = "formant-whistle--parametric-rendering-speech-compression-only-if-bit"
kind = "gotcha"
title = "A parametric rendering of speech is compression only if its bit rate beats a real codec's at the same intelligibility"
source = "2026:formant-whistle"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4342"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **A parametric rendering of speech is compression only if its bit rate beats a real codec's at the same
  intelligibility.** Quantize the rendering's frequency and amplitude tracks (frequencies in cents, hundredths of a
  semitone; amplitudes in dB), code each as the change from the previous 5 ms frame, and take the entropy of those
  changes over the corpus. Render the quantized tracks and rescore them, so the bit rate belongs to something that
  still works. Three formant tones came to 3.6 kbit/s at 10 cents and 1 dB and 2.2 kbit/s at 50 cents and 3 dB,
  at 77–80% of words either way. Codec2 1200 (ffmpeg `libcodec2 -mode 1200`, 8 kHz) used 1.2 kbit/s for 97.5% of
  words, and Opus at a 6 kbit/s target (`libopus -b:a 6k -application voip`, 6.9 kbit/s measured with the Ogg
  container) 99%. By that test the tones are not compression: Codec2 keeps more words in a third of the bits.
  (`formant-whistle` Finding 7)
