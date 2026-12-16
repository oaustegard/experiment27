+++
id = "unlimited-svg-pack--test-vision-model-at-input-size-card"
kind = "method"
title = "Test a vision model at the input size its card uses (unlimited-svg-pack)"
source = "2026:unlimited-svg-pack"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6649"
section = "Not done"
tags = []
supersedes = []
+++
### Test a vision model at the input size its card uses (unlimited-svg-pack)

- **A model trained at one input size can fail outright at smaller ones, bf16 included.** Unlimited-SVG (DeepSeek-OCR
  family) is run only at 2048 x 2048 in its card. At 512 both bf16 and 4-bit drew a blank-equivalent SVG (SSIM equal to
  an empty render), which first looked like a quantization failure; at 1024 shapes landed in the wrong places. Score
  quantization at the native size, and run bf16 beside it before blaming the quant.
  (`unlimited-svg-pack/results/sizes.json`)
- **Round-to-nearest 3-bit codes on MoE experts broke generation** (eos after 4 tokens on one image) where 4-bit per
  32 weights cost 0.03 SSIM and int8 per row cost nothing. (`unlimited-svg-pack/results/quality.json`)
- **Score a generated SVG over the image's own area**, not the padded square: the model draws the gray padding as
  anything, and a blank white render already scores SSIM 0.73-0.81 on clean graphics, so report that floor beside
  the scores. (`unlimited-svg-pack/run/score_svg.py`)
- **Lazy expert loading needs routing to be concentrated, and Unlimited-SVG's is not**: prefill touches ~55 of 64
  experts per layer and one image's decode needs ~49 for 95% of its routing weight. Measure coverage before building
  a loader. (`unlimited-svg-pack/results/keep.json`)
