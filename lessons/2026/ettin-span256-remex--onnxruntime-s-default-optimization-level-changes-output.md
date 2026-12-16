+++
id = "ettin-span256-remex--onnxruntime-s-default-optimization-level-changes-output"
kind = "gotcha"
title = "onnxruntime's default optimization level changes the output of a weight-only-int8 graph"
source = "2026:ettin-span256-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1356"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **onnxruntime's default optimization level changes the output of a weight-only-int8 graph.** On the Ettin-17m package
  (`DequantizeLinear → MatMul` pairs, activations in fp32), `ORT_ENABLE_ALL` vectors have a median cosine of 0.9997 to
  the graph as written, and a check of pooled state × dequantized weight against the model output fails by 0.003. At
  `ORT_ENABLE_BASIC` the same check passes at 2e-07. Use BASIC whenever a result has to match the graph's own
  arithmetic, such as parity with a hand-written engine or surgery on one layer. (`ettin-span256-remex/run/embed.py`)
