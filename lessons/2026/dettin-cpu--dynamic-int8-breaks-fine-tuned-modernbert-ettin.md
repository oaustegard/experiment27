+++
id = "dettin-cpu--dynamic-int8-breaks-fine-tuned-modernbert-ettin"
kind = "gotcha"
title = "Dynamic int8 breaks a fine-tuned ModernBERT/Ettin encoder at one layer type, the MLP output projection; check accuracy before treating an int8 ONNX export as the deployment path"
source = "2026:dettin-cpu"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2027"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Dynamic int8 breaks a fine-tuned ModernBERT/Ettin encoder at one layer type, the MLP output projection; check accuracy before
  treating an int8 ONNX export as the deployment path.** On the Ettin-17M decision model, onnxruntime dynamic quantization of every
  linear layer took Typed Decisions accuracy from 0.758 to 0.564 (PyTorch dynamic int8: 0.532). Quantizing one class at a time, Wqkv,
  the attention output, the MLP input projection and the head each stayed within 0.006; the MLP output projection alone fell to 0.540.
  Its input is the product of the two halves of the gated MLP, and one per-tensor 8-bit range does not hold it. Leaving that layer in
  fp32 gives 0.740 and 1.47x on one thread, and nothing on four, where MatMul is only 36% of onnxruntime's time. int8 weights with
  float activations (the packed browser models) are unaffected. `encoder-platform-survey` timed int8 exports without scoring them.
  (`dettin-cpu/RESULTS.md` Finding 4)
