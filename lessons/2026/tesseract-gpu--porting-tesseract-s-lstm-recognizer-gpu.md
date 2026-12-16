+++
id = "tesseract-gpu--porting-tesseract-s-lstm-recognizer-gpu"
kind = "method"
title = "Porting Tesseract's LSTM recognizer to the GPU (tesseract-gpu)"
source = "2026:tesseract-gpu"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6331"
section = "Not done"
tags = []
supersedes = []
+++
### Porting Tesseract's LSTM recognizer to the GPU (tesseract-gpu)

- **Prove a port against the library's own numbers, not its CLI text.** A 60-line C++ harness linking Tesseract 5.3.4
  (built inside the hub's `scripts/jail.sh`) dumps `LSTMRecognizer::RecognizeLine`'s softmax and `RecodeBeamSearch`'s
  ids, and a second one dumps every layer, which found the one differing layer in a single run. The `tesseract` binary's
  text is not the recognizer's: page-level word post-processing drops junk characters at line ends.
  (`tesseract-gpu/harness/`)
- **Tesseract's network output depends on the version through its RNG.** Convolve fills out-of-image positions from
  `TRand` seeded with `sample_iteration * 0x10000001`; 5.0 to 5.3.x use `std::minstd_rand`, current master a 64-bit LCG.
  Border columns, and sometimes a line's first or last character, change with it. (`tessgpu/ref.py` `TRand`)
- **tessdata_fast (8-bit) parity needs float32 op for op.** Scale multiply, lookup-table interpolation, gate math and
  `IntCastRounded(float)`, which adds `0.5F` in float: in float64, 20 to 24% of lines diverged within a step or two of a
  rounding flip; in float32, 0 of 686. On Apple's GPU the WGSL kernels still diverge on 4/343 such lines (fused
  multiply-adds), while SwiftShader matches them all; float (tessdata_best) models match on both. (`tessgpu/ref.py`)
- **Greedy CTC is not Tesseract's decoder.** Argmax per step gives Tesseract's text on 76 to 85% of lines at the same
  CER; the ported `RecodeBeamSearch` (no dictionary) matches 1,372/1,372. (`tessgpu/beam.py`, `web/beam.js`)
- **A 36-px-high line read with `--psm 13` reaches the network unscaled**, so parity tests need no Leptonica resampling.
- **Packed variable-length batches on WebGPU: never scan the line table per thread.** One thread per pixel scanning 343
  line records made the first conv stage 60 ms on a Mac; a binary search over the packed offsets and fusing conv with
  max-pooling (no 462 MB intermediate) fixed it. Normalising byte pixels through a 256-entry float table per line keeps
  the CPU's float32 arithmetic exactly on the GPU (WGSL division only promises 2.5 ULP) and quarters the upload.
  (`tesseract-gpu/web/kernels/conv.js`)
- **If GPU throughput is flat across batch sizes and across models of different compute, the host is the bottleneck.**
  The PyTorch engine read 289 lines/s on a T4 whether the model did 1x or 3x the work, all in per-line NumPy index
  building. (`tesseract-gpu/results/kaggle_t4_server_bench_1.json`)
- **Indra OCR's weight licence (modified OpenRAIL-M, Attachment A 2(c)) bars any use by anyone offering a product that
  competes with Datalab's, with no personal or research exception** (unlike the $20M revenue and funding clauses), and
  section 8 applies the licence to the models' output. Its code is Apache-2.0. A page that loads the weights must carry
  the licence and its use restrictions. (`tesseract-gpu/NOTICE.md`, `indra-browser/NOTICE.md`)
- **Test-time augmentation of a CTC OCR model: the oracle over perturbations is large and unreachable.** Twelve small
  page perturbations of Indra OCR (gamma, contrast, binarization, stroke width, blur, sharpen, rescale, gray conversion)
  each run over the whole benchmark (an arm) fixes and breaks a few hundred OmniParseBench pass/fail tests; none beats the plain reading beyond noise (best +0.13, CI
  −0.46 to +0.72). The best reading per page by
  ground truth is +5.53 on the benchmark headline, but 551 of the 1,087 fixable tests flip under only one or two arms (luck, not signal). The
  model's mean CTC peak probability does not select across arms: low-contrast and lightened inputs raise it
  regardless of correctness, so a confidence pick scores −0.06. Averaging per-timestep posteriors over crop variants
  with fixed boxes is neutral (−0.03). Confidence is not comparable across input perturbations; budget a trained
  selector before counting on any oracle from multiple passes or multiple engines. (`indra-browser/RESULTS.md` Round 6)
- **A line recognizer that scales to a fixed height needs a tight crop.** Tesseract's eng network sees 36 px; a line
  crop with generous margins reaches it with smaller text. Cropping to the ink (flat-fielded pixels under 128, 4 px
  pad) took eng best from 1.06% to 0.28% CER on clean synthetic lines and shaded ones from 1.48% to 0.52% with
  flat-fielding (`tessgpu/lineprep.py`, `results/crop_check.json`). Check how a benchmark's crops were cut before
  comparing recognizers on it.
- **Tesseract's failures on uneven lighting are in its binarized layout, not its recognizer.** The CLI (`--psm 7`)
  returned empty text on 13 of 300 shaded lines because its blob finding works on a thresholded page; the LSTM reads
  greyscale (`Tesseract::BestPix()` prefers the original image). (`results/flatfield_check.json`)
- **nielsr/funsd (the parquet FUNSD on the Hub) stores boxes scaled to 0-1000 on both axes**, LayoutLM style; x
  reaches 931 on 754-px-wide pages. Used as pixels they crop the wrong text; multiply by width/1000 and height/1000.
  (`tesseract-gpu/run/make_real.py`)
- **SROIE's line transcriptions are uppercase even where the receipt prints lowercase.** Score it case-insensitively,
  and filter before training on it: a third of the lines from receipts 30 onward had an all-caps label over lowercase
  print by the stock model's reading. (`tesseract-gpu/run/ft/sroie_train.py`)
- **Tesseract's LSTM word lists are worth porting with the beam search.** The dictionary path of `RecodeBeamSearch`
  (punc, word and number dawgs; constants 2.25, -0.085, -25/7) matches Tesseract's dict-on ids on 2,972/2,972 lines
  and lowers CER on every set (real scans 13.04% to 12.26%), at about 1.6x the decode time; its losses are mostly
  apostrophe style. (`tesseract-gpu/tessgpu/beam_dict.py`, `results/beam_dict.json`)
- **To fine-tune a tessdata_best model outside Tesseract's trainer, patch the weights in place.** Record each float64
  matrix's byte offset while parsing the lstm component and write original + (trained - initial) back at the same
  offsets: an untrained export is byte-identical, and stock Tesseract loads the result. The CTC blank is the model's
  `null_char`; targets are the recoder's codes for each unichar. (`tesseract-gpu/tessgpu/tessnet.py`)
- **Training a 1.4M-parameter LSTM OCR network on 4 shared CPUs ran at 39 s a step (batch 24)**; move it to a GPU
  before the first real run. (`tesseract-gpu/run/ft/`)
