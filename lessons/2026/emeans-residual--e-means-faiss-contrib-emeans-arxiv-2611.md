+++
id = "emeans-residual--e-means-faiss-contrib-emeans-arxiv-2611"
kind = "gotcha"
title = "e-means (faiss `contrib/e_means`, arXiv 2611.09501) reproduces at n=90k on 4 CPUs: Lloyd's 25-iteration held-out error in 1 to 3 passes, 1.6 to 10.2 times sooner"
source = "2026:emeans-residual"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2368"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **e-means (faiss `contrib/e_means`, arXiv 2611.09501) reproduces at n=90k on 4 CPUs: Lloyd's 25-iteration held-out error in 1 to 3 passes, 1.6 to 10.2 times sooner.** The gain grows with k because one e-means pass costs 7.3 faiss Lloyd iterations at k=16 (88 small batches, fixed overhead each) and 1.2 at k=4,096. Error at convergence is 0.2% lower at k=16 and 1.8% at k=4,096. Not in the faiss-cpu 1.15.1 wheel: sparse-clone faiss main, put `contrib/` on `sys.path`, `from e_means import NumpyEmeans`. When comparing against `faiss.Kmeans`, pass `max_points_per_centroid` large (the default subsamples to 256 per centroid) and step it with `niter=1` plus `init_centroids` to get per-iteration centroids; stepped and direct runs gave identical centroids. (`emeans-residual/RESULTS.md` findings 1-4)
