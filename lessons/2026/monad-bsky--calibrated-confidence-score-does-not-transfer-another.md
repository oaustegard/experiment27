+++
id = "monad-bsky--calibrated-confidence-score-does-not-transfer-another"
kind = "gotcha"
title = "A calibrated confidence score does not transfer to another model's answers on the same query"
source = "2026:monad-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2585"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A calibrated confidence score does not transfer to another model's answers
  on the same query.** Needle's head separated its own correctness (mean 0.584
  right / 0.392 wrong) and was flat-to-inverted on Monad's (0.486 / 0.532),
  getting *worse* at higher thresholds: at confidence ≥ 0.8 Needle was 0.867
  accurate and Monad 0.400. Calibration is a property of the model that emitted
  it, not a difficulty score for the input. Do not reuse one model's confidence
  to gate another's output. (`monad-bsky/synergy.py`)
