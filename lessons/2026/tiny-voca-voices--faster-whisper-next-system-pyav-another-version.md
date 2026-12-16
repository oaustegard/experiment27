+++
id = "tiny-voca-voices--faster-whisper-next-system-pyav-another-version"
kind = "gotcha"
title = "faster-whisper next to a system PyAV of another version fails in `decode_audio`"
source = "2026:tiny-voca-voices"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:849"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **faster-whisper next to a system PyAV of another version fails in `decode_audio`** (`open() got an unexpected
  keyword argument 'metadata_errors'`). Pass a float32 numpy array at 16 kHz instead of a path. (`tiny-voca-voices`)
