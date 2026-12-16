+++
id = "bonsai-metal-bench--apple-silicon-what-slows-gpu-decoding-local"
kind = "gotcha"
title = "Apple Silicon: what slows a GPU decoding a local model (bonsai-metal-bench, ane-workloads)"
source = "2026:bonsai-metal-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3847"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
### Apple Silicon: what slows a GPU decoding a local model (bonsai-metal-bench, ane-workloads)

Measured on an M5 Max (128 GB) running Ternary Bonsai 2.5 27B through the PrismML llama.cpp fork, decode about 47 tok/s.

- **CPU memory streaming costs GPU decode about a third; CPU arithmetic and matrix math do not.** Six CPU processes
  streaming memory cut decode by 33 to 37% (prefill 21 to 24%) in two runs. Six processes of NEON arithmetic or Accelerate
  sgemm were within noise (-4% to +1%). The GPU and CPU share one memory system, so the load that matters is bytes,
  not cores. Run background work that reads large buffers at a time the GPU is idle. (`bonsai-metal-bench/RESULTS.md`, Finding 6)
- **A Core ML model running continuously on the Neural Engine costs GPU decode 7 to 10%** (a 17M-parameter encoder at
  about 1,000 pairs per second: 45.5 to 40.8, 45.0 to 41.8 and 45.1 to 41.7 tok/s). A synthetic 4 GFLOP encoder cost
  within noise. The same models on the CPU slowed 44 to 89% when the GPU was busy, so Neural Engine placement is what
  makes the work affordable beside a GPU. (`ane-workloads/RESULTS.md`, Finding 4)
- **Bonsai's MTP head gains 1.19x on Metal at 0.914 draft acceptance** (45.8 to 54.3 tok/s, one drafted token; prefill
  unchanged), well under the 1.9x a free verify would give. (`bonsai-metal-bench/RESULTS.md`, Finding 5)
- **A GPU Bridge timing on a Mac overstates native Metal by about 1.3x for kernels that stream memory and
  1.5x for kernels that loop; dispatch counts carry over unchanged.** On one M5 Max, the same kernels through
  Chrome 158's WebGPU and through native Metal: a dispatch inside a pass cost 1.2 to 1.3 µs on the GPU through
  either; copy and triad at 64 MB and up took 1.28 to 1.38x as long through WebGPU (about 545 GB/s natively,
  391 to 429 through Chrome); a 4,096-step multiply-add loop with no memory traffic took 1.52 to 1.58x; a
  matrix-vector product took 1.42 to 1.61x. Metal's fast and safe math modes differed by under 5%. Chrome
  rounds WebGPU timestamp queries to 65.536 µs, so repeat a short kernel within one pass and divide.
  (`metal-calib/README.md`, `results/ratio*.json`)
- **A Metal compute kernel file compiles as C++ on Linux behind a nine-line stand-in for `<metal_stdlib>`, so a WGSL
  port of it can be checked without a Mac.** Define `kernel` and `device` as empty, `constant` as `const`, `half` as
  `_Float16` and `uint3` as a struct, pass `-Wno-unknown-attributes` for the `[[buffer(n)]]` attributes, and call each
  kernel once per thread of the grid. Built with `-ffp-contract=off`, 14 kernels matched their WGSL ports on SwiftShader
  to 1e-4, and a WGSL kernel with one constant changed failed. This covers kernels that use scalars and pointers only;
  vector types and Metal intrinsics would need a larger stand-in. (`metal-calib/test/shim/metal_stdlib`, `test/ref.cpp`)
- **`ct.models.MLModel(path).get_compiled_model_path()` hands back a path that dies with the model object.** The temporary
  is garbage-collected, coremltools deletes the compiled `.mlmodelc`, and `MLComputePlan.load_from_path` then fails with
  "model is not found at URL". Keep the `MLModel` in a variable until the plan has loaded. (`ane-workloads/crossenc_coreml.py`)
- **A GPU rate "during" a workload needs a window longer than one `llama-bench` run.** `llama-bench` reloads the model
  per run and reports one rate per finished run, so a 4 to 40 s workload usually overlaps no finished run and the rate
  comes back empty. Size the workload to several runs, or check `gpu_busy_fraction`. (`ane-workloads/common.py`)
- **Apple Vision OCR is fast and weak on this benchmark; the loss is the recogniser, not the conversion.** 183 ms per page
  and a score of 29 (text) or 40 (documents arm) against 79 for Indra OCR on the same 2,937 Omni Parse Bench pages; our
  adapter lost 6 and 60 of 3,684 plain-text tests. (`ane-workloads/RESULTS.md`, Findings 6 and 7)
- **Time a network on each compute unit before moving it to the Neural Engine.** Indra's recogniser (a convolutional net with squeeze-and-excite blocks and a width mask) ran in 68.9 ms for a 16-line batch on the Neural Engine and 7.8 ms through Core ML on the CPU; its detector ran in 1.5 ms against 7.6. Core ML's op placement said 90% of the recogniser was on the Neural Engine, and that told nothing about speed. (`indra-coreml/RESULTS.md`, Findings 3 to 5)
- **Half precision on the Neural Engine changes a pipeline's output without changing its score.** The same Core ML models gave identical markdown on 14 of 15 pages in fp32 on the CPU and on 2 of 15 in fp16 on the Neural Engine, and scored 60.9% against 60.9% on 250 pages (paired gap 0.0001). Thresholded outputs (detector boxes) move a line; check the benchmark, not text equality. (`indra-coreml/RESULTS.md`, Findings 1 and 2)
- **A conv net's output inside the image depends on how far you pad it.** Padding a page's detector input with zeros to a bigger canvas changed the output by up to 36 more than 8 pixels from the page edge (output range 72), because layers past the first see the padded region's activations, not zeros. Convert one model per exact input size, or test a canvas before using it. (`indra-coreml/results/det_padding.json`)
- **Convert ONNX to Core ML in a process of its own.** onnx2torch plus coremltools needed `Clip` rewritten as Less/Where (its Min/Max become an empty concat), rank-6 reshapes and DepthToSpace as grouped convolutions, and `onnxsim` folding at fixed shapes. torch 2.7 on Apple Silicon segfaulted in NNPACK's convolution while tracing (turn NNPACK off), and a process holding both ONNX Runtime and Core ML models crashed when Core ML freed a numpy input on its own queue without the GIL (keep a reference to recent inputs). (`indra-coreml/onnx_prep.py`, `builders.py`, `indra_coreml.py`)
