+++
id = "account-routing-tier--readme-states-project-s-identity-not-inventory"
kind = "gotcha"
title = "A README states a project's identity, not its inventory — do not build a router from front matter"
source = "2026:account-routing-tier"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2905"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A README states a project's identity, not its inventory — do not build a
  router from front matter.** Routing queries to the right repo by embedding
  READMEs failed on scikit-learn: its `README.rst` contains **zero** occurrences
  of "gradient boosting", "one-hot", "cross validation", "sparse" or "estimator"
  while its tree has 296 files matching "sparse" and 311 matching "estimator" —
  it is badges, install instructions and links. A card built from repo-level
  tf-idf terms plus module paths beat the front-matter card at every k **with
  2.5x fewer chunks**. The trap is that the front-matter card *looks* obviously
  right, and a related real bug (the card list held only `README.md`, so a repo
  shipping `README.rst` had no README at all) supplies a plausible wrong
  explanation for its failures — fixing that moved recall@1 47% -> 43%.
  (`account-routing-tier/RESULTS.md`)
