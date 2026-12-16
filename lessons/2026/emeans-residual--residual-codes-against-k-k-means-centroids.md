+++
id = "emeans-residual--residual-codes-against-k-k-means-centroids"
kind = "gotcha"
title = "Residual codes against K k-means centroids raise remex recall at every width, but price the centroid table before choosing K, and do not spend effort on the trainer"
source = "2026:emeans-residual"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2367"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Residual codes against K k-means centroids raise remex recall at every width, but price the centroid table before choosing K, and do not spend effort on the trainer.** Quora EmbeddingGemma 2, 100,000 vectors, d=768, remex 2's centred estimator applied per cell (`q.c + c.r + ||r|| (q-c).u_hat / kappa`): recall@10 at 1 bit goes 0.840 (one mean) to 0.852 / 0.866 / 0.879 / 0.891 at K = 16 / 256 / 1,024 / 4,096, at 2 bits 0.913 to 0.942, at 4 bits 0.972 to 0.983, for at most 1.5 B per row. The fp32 table is `K*d*4/n` B per vector: 126 B at K=4,096 and n=100k, more than the 96 B a second bit costs for 0.913. fp16 halves it with no change in recall. Lloyd at 25 iterations, e-means at 2 or 5 passes and Lloyd at 2 iterations all land within 0.005 of each other; K untrained random points score below the single mean until K=4,096 (0.785 at K=16). Lower k-means MSE did not give better IVF cells either. (`emeans-residual/RESULTS.md` findings 5-9)
