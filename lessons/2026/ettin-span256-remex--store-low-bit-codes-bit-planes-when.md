+++
id = "ettin-span256-remex--store-low-bit-codes-bit-planes-when"
kind = "gotcha"
title = "Store low-bit codes as bit-planes when a GPU scan has to read several widths"
source = "2026:ettin-span256-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1348"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Store low-bit codes as bit-planes when a GPU scan has to read several widths.** remex packs 3-bit codes eight
  to three bytes, which straddle u32 words. Writing each post's codes as one 256-bit plane per code bit (top bit
  first, `np.packbits` order) lets one WGSL loop read 2, 3 or 4 bits by OR-ing the same bit of each plane, with
  the width as a shader constant, at the same bytes as remex's packing. The first planes alone are the
  coarser codes. (`ettin-span256-remex` round 3; oaustegard.github.io `bsky/answer-search/scan256.js`)
