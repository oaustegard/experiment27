+++
id = "bts-coordinates--paraphrase-target-before-believing-single-target-retrieval"
kind = "method"
title = "Paraphrase the target before believing a single-target retrieval number"
source = "2026:bts-coordinates"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:72"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
- **Paraphrase the target before believing a single-target retrieval number.**
  Replacing only the target document's title with a meaning-preserving
  paraphrase, holding pool, query, axes and encoder fixed, moved its rank by up
  to 383 places and moved reads-to-hit from 1 to never — larger than every
  effect the experiment was built to measure. Three paraphrases cost one
  subagent call. Without them the first pass would have shipped a mechanism
  claim built on one wording of one title. (`bts-coordinates/run_B_and_control.py`)
