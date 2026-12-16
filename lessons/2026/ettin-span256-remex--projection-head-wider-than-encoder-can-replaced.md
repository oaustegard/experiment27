+++
id = "ettin-span256-remex--projection-head-wider-than-encoder-can-replaced"
kind = "gotcha"
title = "A projection head wider than the encoder can be replaced inside the model, and a quantizer's rotation folds into the same matrix"
source = "2026:ettin-span256-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1332"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A projection head wider than the encoder can be replaced inside the model, and a quantizer's rotation folds into the same matrix.**
  Ettin-17m pools 256 numbers and widens them to 768 with one bias-free matrix W. With W = A S Bᵀ (SVD), the 256 × 256
  head A S gives float search identical to the 768-dim model (scores within 1.1e-06 on 61,686 posts), and multiplying
  it by remex's rotation makes the model emit rotated coordinates, so encoding with `rotation="none"` reproduces remex's
  own codes (99.9997% of 4-bit codes with an fp32 head, 97.9% with an int8 ±127 head, each miss one level away). The rotation is still needed: quantizing the SVD coordinates directly costs 0.035
  recall@10 at 4 bits. Dropping the head and using the pooled state is a different model (0.602 top-10 agreement),
  because W stretches directions unequally. As with EG2, fewer dims lose at the same bit width (2 bits: 0.763 vs 0.857)
  and win at the same bytes (3 bits × 256 at 104 B: 0.868 vs 0.721 for 1 bit × 768). A head with a bias needs one more
  dimension. (`ettin-span256-remex/RESULTS.md`)
