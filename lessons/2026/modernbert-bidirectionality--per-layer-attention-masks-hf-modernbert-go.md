+++
id = "modernbert-bidirectionality--per-layer-attention-masks-hf-modernbert-go"
kind = "method"
title = "Per-layer attention masks in HF ModernBERT go in through a forward pre-hook, not the `attention_mask` argument"
source = "2026:modernbert-bidirectionality"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5688"
section = "Not done"
tags = []
supersedes = []
+++
### Per-layer attention masks in HF ModernBERT go in through a forward pre-hook, not the `attention_mask` argument

`ModernBertModel.forward` turns a 2D mask into a dict keyed by layer *type*
(`full_attention`, `sliding_attention`) and hands each layer the mask for its
type, so there is no per-layer entry point. Register
`layer.register_forward_pre_hook(fn, with_kwargs=True)` on each
`model.model.layers[l]` and replace `kwargs["attention_mask"]` with a
`(B, 1, L, L)` additive float mask (0 allowed, `finfo.min` blocked) built as
`arm_mask AND base_mask`, where the base is all-true for global layers and
`|i−j| ≤ config.sliding_window` (64) for local ones, with
`attn_implementation="eager"` (same speed as sdpa on CPU at 256 tokens, and it
returns attention weights). Two tests keep it honest: an all-true arm must
reproduce the stock logits to 1e-4, and under a full causal arm perturbing
tokens after `i` must leave the output at `i` unchanged. With no padding the
mask broadcasts over the batch. (`modernbert-bidirectionality/masks.py`)
