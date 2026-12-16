+++
id = "rabitq-vs-remex--centered-quantizer-scored-inner-product-should-multiply"
kind = "gotcha"
title = "A centered quantizer scored by inner product should multiply its error by `||q-mu||`, not `||q||`, and store `<mu,r>` exactly"
source = "2026:rabitq-vs-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2372"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A centered quantizer scored by inner product should multiply its error by `||q-mu||`, not `||q||`, and store `<mu,r>` exactly.** With `x = mu + r`, `<q,x> = <q,mu> + <mu,r> + <q-mu, r>`; only the last term needs the codes. Reading `<mu,r>` off the quantized residual and scoring `<q, r_hat>` with the raw query puts the quantization noise under `||q||` (21.7 on SPECTER2) instead of `||q-mu||` (8.4). faiss `IndexRaBitQ` does it the right way (`q.mu + <mu,r> + ||r|| <q-mu, o_bar> / c`, centred on the corpus mean); remex's centered mode did not. Porting only that formula to remex's centered Lloyd-Max codes (store fp32 `||r||` and fp16 `<mu,r>`, +2 B, plus one per-width constant `E[c]` = mean `cos(u_hat,u)`) moved SPECTER2 broad R@10 from .689 / .853 / .917 / .953 to .812 / .903 / .943 / .967 at 1-4 bits and tied faiss RaBitQ (.809 / .903 / .944 / .971) with every CI spanning zero. Dividing by a stored per-vector `<u_hat,u>` (the RaBitQ `<o_bar,o>` correction) does not do this: it is unbiased and ranks worse than remex centered by 0.04-0.17. `1/E[c]` matters only at 1 bit (+0.038). remex's centered `norms` column is neither `||x||` nor `||x-mu||` (it solves `||mu + m u_hat|| = ||x||`), so `||r||` and `<mu,r>` need their own storage. `<mu,r>` computed from the codes collapses to R@10 .59. (`rabitq-vs-remex/RESULTS.md`)
