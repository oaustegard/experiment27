+++
id = "account-routing-tier--ranking-group-best-member-rewards-having-more"
kind = "gotcha"
title = "Ranking a group by its best member rewards having more members"
source = "2026:account-routing-tier"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2917"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Ranking a group by its best member rewards having more members.** Splitting
  large repos into several routing cards, to fix a genuine 350x capacity
  imbalance, made ranking *worse* at low k (recall@1 53% -> 47% for 3.7x the
  cards) because a repo's score was the max over its cards: more cards is more
  draws from the score distribution, so a split group's maximum rises for
  reasons unrelated to relevance. Any per-group aggregation over a variable
  number of items needs a count correction; `max` has none, and neither does
  "best chunk per file" when files differ wildly in length.
  (`account-routing-tier/RESULTS.md`)
