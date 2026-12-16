+++
id = "ettin-kernel-profile--merge-lora-into-31-int8-codes-at"
kind = "negative"
title = "Merge a LoRA into ±31 int8 codes at the base scale / 4, not back to ±31 (ettin-kernel-profile)"
source = "2026:ettin-kernel-profile"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4935"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### Merge a LoRA into ±31 int8 codes at the base scale / 4, not back to ±31 (ettin-kernel-profile)

Codes held to ±31 leave int8 room to absorb a merged LoRA delta. Set each column's scale to the base scale / 4
(/ 3 or / 2 where base plus delta passes 31.75 base steps): the base codes become exact multiples and only the
delta rounds. On the invoice spike (500 questions) that kept accuracy 0.834 = 0.834 with 99.2% of answers unchanged;
requantizing the merge to ±31 changed 7%. The delta reached 33 base steps, so expect some columns to need / 3.
The merge costs ~0.5 s of JavaScript per spike, which rules it out for a page that switches spikes per decision.
(`ettin-kernel-profile/results/summary.json` `merge`)
