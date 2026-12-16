+++
id = "luna-onprem-tco--deepseek-v4-pro-1-6t-decode-throughput"
kind = "anchor"
title = "DeepSeek V4 Pro 1.6T decode throughput on Blackwell"
source = "2026:luna-onprem-tco"
origin = "oaustegard/experiments@4625759a147e:ANCHORS.md:52"
section = "Published constants"
tags = []
supersedes = []
value = "976 tok/s/GPU (8×B200) and 6,644 tok/s/GPU (GB200 NVL72), both @105 tok/s/user"
citation = "SemiAnalysis InferenceX, **via search-result summary — inferencex.semianalysis.com was egress-blocked**"
covered_range = "**decode only**, one model, two operating points on the interactivity curve"
gap = "**Says nothing about prefill**, which is the token class the whole cost question is about — so `luna-onprem-tco` models prefill from FLOPs×MFU and the anchor cannot check it. Also single-vendor and single-serving-stack: an SGLang or vLLM version change moves these by tens of percent. Back-solves to ~7% MFU, which is *consistent with* GEMV-bound decode but would also be consistent with a badly-tuned deployment."
+++
- **anchor**: DeepSeek V4 Pro 1.6T decode throughput on Blackwell
- **value**: 976 tok/s/GPU (8×B200) and 6,644 tok/s/GPU (GB200 NVL72), both @105 tok/s/user
- **source**: SemiAnalysis InferenceX, **via search-result summary — inferencex.semianalysis.com was egress-blocked**
- **covered range**: **decode only**, one model, two operating points on the interactivity curve
- **gap**: **Says nothing about prefill**, which is the token class the whole cost question is about — so `luna-onprem-tco` models prefill from FLOPs×MFU and the anchor cannot check it. Also single-vendor and single-serving-stack: an SGLang or vLLM version change moves these by tens of percent. Back-solves to ~7% MFU, which is *consistent with* GEMV-bound decode but would also be consistent with a badly-tuned deployment.
- **used in**: `luna-onprem-tco/params.json:hardware`, `model.py::decode_tok_s`
