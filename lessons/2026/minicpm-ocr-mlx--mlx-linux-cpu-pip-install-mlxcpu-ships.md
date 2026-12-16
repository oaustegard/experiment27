+++
id = "minicpm-ocr-mlx--mlx-linux-cpu-pip-install-mlxcpu-ships"
kind = "gotcha"
title = "MLX on Linux CPU (`pip install \"mlx[cpu]\"`) ships the netlib reference BLAS"
source = "2026:minicpm-ocr-mlx"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:997"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **MLX on Linux CPU (`pip install "mlx[cpu]"`) ships the netlib reference BLAS.** A 2048² fp32
  matmul took 4.2 s against numpy's 0.14 s; bf16 has no fast path either, so a bf16 checkpoint ran
  11 CPU-minutes without finishing one 1.3B forward pass. Convert to fp32 for CPU work and run with
  `LD_PRELOAD=<any libopenblas*.so>` (OpenCV's wheel ships one in `opencv_python.libs/`): 10×
  faster, same results. Quantized matmuls stay slow (a 4-bit 1.3B VLM: ~2 tok/s).
  (`minicpm-ocr-mlx/README.md`, caveats)
