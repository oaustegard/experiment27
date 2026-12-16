+++
id = "bekko-embedding-bench--one-bit-beats-two-inversion-property-encoder"
kind = "gotcha"
title = "The one-bit-beats-two inversion is a property of the encoder, so test it per encoder — never inherit it"
source = "2026:bekko-embedding-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3296"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **The one-bit-beats-two inversion is a property of the encoder, so test it
  per encoder — never inherit it.** 1-bit beat 2-bit on SPECTER2 and inverted
  on Jina; on bekko-embedding-v1, **2-bit beats 1-bit in all 8 (variant x dim)
  cells**, by up to 0.129 R@10 and largest at the narrowest width. A `.kb`
  built on a new encoder must re-measure the bit ladder before inheriting the
  1-bit default. (`bekko-embedding-bench/RESULTS.md`)
