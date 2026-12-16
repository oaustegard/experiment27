+++
id = "eg2-ocr-probe--score-feature-probe-against-free-tool-first"
kind = "negative"
title = "Score a feature probe against the free tool first: EG2 reads letters, Tesseract reads them 6x better (eg2-ocr-probe)"
source = "2026:eg2-ocr-probe"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4456"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### Score a feature probe against the free tool first: EG2 reads letters, Tesseract reads them 6x better (eg2-ocr-probe)

A CTC probe on EmbeddingGemma 2's frozen vision encoder passed its pre-set bar (1.53% CER on synthetic printed
lines, against 73.87% for random weights), and still lost to Tesseract 5 at 0.26% on the identical lines with no
training. The probe's bar was set against the random control; the decision needed the baseline. Run the existing
free tool on the probe's evaluation set first: it costs a minute of CPU and can make the probe unnecessary.
On IAM handwriting the same probe reached 14.70% CER against TrOCR-small's 6.16%. (`eg2-ocr-probe/baselines.py`,
`iam_baselines.py`)
