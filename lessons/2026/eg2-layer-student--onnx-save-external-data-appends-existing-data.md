+++
id = "eg2-layer-student--onnx-save-external-data-appends-existing-data"
kind = "gotcha"
title = "`onnx.save` with external data appends to an existing data file"
source = "2026:eg2-layer-student"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1247"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`onnx.save` with external data appends to an existing data file.** Re-exporting into
  the same directory doubles the data file and the model still loads; delete the old
  files first. `quantize_dynamic` names its data `model.onnx.data`, `onnx.save`
  `model.onnx_data`: count both. (`eg2-layer-student/ERRORS.md` 4, 5)
