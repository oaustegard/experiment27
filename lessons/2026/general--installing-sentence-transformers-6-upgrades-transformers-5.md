+++
id = "general--installing-sentence-transformers-6-upgrades-transformers-5"
kind = "gotcha"
title = "Installing sentence-transformers 6 upgrades transformers to 5.x"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2001"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Installing sentence-transformers 6 upgrades transformers to 5.x**, which nests ModernBERT's RoPE bases
  under `rope_parameters`; code reading `global_rope_theta` breaks. Pin transformers again after.
