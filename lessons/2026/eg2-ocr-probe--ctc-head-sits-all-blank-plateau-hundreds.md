+++
id = "eg2-ocr-probe--ctc-head-sits-all-blank-plateau-hundreds"
kind = "gotcha"
title = "A CTC head sits on the all-blank plateau for hundreds of steps"
source = "2026:eg2-ocr-probe"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1238"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A CTC head sits on the all-blank plateau for hundreds of steps.** On frozen features with a BiLSTM head, 300
  steps at batch 64 gave 100% character error rate for both a pretrained and a random encoder; the pretrained one
  was at 6% by step 500. A short CTC smoke run shows the pipeline works, not whether the features read.
  (`eg2-ocr-probe/RESULTS.md`)
