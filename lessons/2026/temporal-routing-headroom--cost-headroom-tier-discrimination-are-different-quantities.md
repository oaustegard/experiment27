+++
id = "temporal-routing-headroom--cost-headroom-tier-discrimination-are-different-quantities"
kind = "gotcha"
title = "Cost headroom and tier discrimination are different quantities, and an oracle number reports the first while a router needs the second"
source = "2026:temporal-routing-headroom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4043"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Cost headroom and tier discrimination are different quantities, and an oracle number
  reports the first while a router needs the second.** On `temporal-routing-headroom`'s
  paired task set the oracle router costs 0.473x all-strong, which reads like ample room
  for a router. Almost all of it comes from the nine of fourteen tasks BOTH tiers solve:
  route those cheap and the saving follows, with nothing to predict. The tiers actually
  disagree on one task, and four more defeat both. So the set can measure a
  cascade that escalates on verified failure, and cannot measure a router that predicts
  which tasks need the expensive tier. Before believing a routing experiment has signal,
  report |W \ S| and |S \ W| next to the oracle ratio; a large ratio with a tiny symmetric
  difference means the cheap tier is simply good enough. (`temporal-routing-headroom/RESULTS.md`)
