+++
id = "paddleocr-vl-pack--layout-model-plus-small-ocr-versus-document"
kind = "method"
title = "Layout model plus small OCR versus a document VLM (paddleocr-vl-pack)"
source = "2026:paddleocr-vl-pack"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6411"
section = "Not done"
tags = []
supersedes = []
+++
### Layout model plus small OCR versus a document VLM (paddleocr-vl-pack)

- **A layout model in front of a small CTC recognizer matches a 0.9B document VLM on plain text; route only the math
  to the VLM.** PP-DocLayoutV4 boxes read by PP-OCRv6 small (6.3 MB) scored 0.987 against PaddleOCR-VL-1.8's 0.991 on
  55 plain-text regions of 12 OmniDocBench pages, and 0.676 against 0.802 on 36 regions with inline LaTeX. The layout
  model labels inline formulas itself, so "VLM if an inline-formula box sits inside the region" caught 31 of 36 math
  regions with 1 false alarm and scored 0.9125 against all-VLM's 0.9161 in 44% of the VLM's time. Before paying for a
  VLM on every region, measure the split by content type. (`paddleocr-vl-pack` Findings 4-5)
- **4-bit per-32 weights in every part of a 0.9B OCR VLM, token table and output head included, cost at most about a
  point on 90 crops** (-0.005, 95% interval -0.012 to +0.001, against ground truth), where Granite Docling and
  Whisper lost accuracy with 4-bit parts. Score a pack against ground truth: only 76% of the 4-bit outputs were
  identical to bf16's, and most differences did not change the score. (`paddleocr-vl-pack` Finding 2)
- **A detector's ONNX file quantizes to int8 per output channel with no visible change; 4-bit breaks its boxes.**
  PP-DocLayoutV4 at int8 (codes plus a `DequantizeLinear` per weight) shrank from 123 to 35 MB gzipped and matched
  fp32's regions with F1 0.994 on 40 pages; 4-bit per 32 fell to 0.936 and a mean IoU of 0.79. In a paddle2onnx
  graph some Constant nodes feed nested subgraphs, so a constant with no consumer in the main graph is not dead:
  dropping them made the file invalid. (`paddleocr-vl-pack` Finding 8, `run/layout_quant.py`)
- **On a real GPU, profile the JavaScript around a small ONNX model before the model.** PP-DocLayoutV4 ran in 75 to
  89 ms per page on WebGPU on a Mac, while the page's bicubic resize in JavaScript took 438 ms. PaddleOCR-VL's time on
  the same Mac was 78% vision encoder for a 1,200 x 900 image, and the 4-bit and int8 packs ran at the same speed.
  (`paddleocr-vl-pack` Finding 9)
- **onnxruntime-web 1.31.1's WebGPU backend refuses MaxPool with `ceil_mode=1`.** When the pool has stride 1 and SAME
  padding the attribute cannot change the output, so set it to 0 in the graph (`paddleocr-vl-pack/run/layout_onnx_webgpu.py`
  checks the condition and refuses otherwise). The WebAssembly backend takes the graph unchanged.
- **An R2 object stored with `Content-Encoding: gzip` reports the compressed `Content-Length` while `fetch` streams
  the inflated bytes,** so a progress bar from that header passes 100%; and `curl` without `--compressed` gets the
  inflated bytes, so a checksum against the uploaded `.gz` file looks like corruption. Compare against the
  decompressed file. (`paddleocr-vl-pack/web/app.js`, upload check)
- **A Colab job that quantizes a CPU copy of a model next to the original can be OOM-killed with nothing in its log**
  (12 GB host RAM, 0.9B fp32 model): the log just stops after the last line. Keep the model on the GPU and quantize
  there. (`paddleocr-vl-pack/run/make_kaggle.py`)
- **In Node, `fs.readFileSync(f).buffer` of a small file is the shared buffer pool,** not the file: slice it with
  `byteOffset` and `byteLength` before viewing it as a typed array. A parity test read the wrong bytes and reported a
  label mismatch. (`paddleocr-vl-pack/test/check_layout.mjs`)
