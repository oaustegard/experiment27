+++
id = "gemini-drafter--cross-family-judge-panel-shows-self-preference"
kind = "negative"
title = "A cross-family judge panel shows self-preference worth about half a point on a 7-point scale"
source = "2026:gemini-drafter"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4412"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
- **A cross-family judge panel shows self-preference worth about half a point on a 7-point scale.** In `gemini-drafter`, Opus and Sonnet judges and a `gemini-4-carbon` judge rated the same shuffled, unlabelled Opus and Gemini drafts in identical prompts. The Gemini judge favoured Gemini's drafts by +0.43 on register and +0.70 on focus more than the Claude judges did. A model-versus-model comparison judged by one family alone carries that bias in a known direction. Use judges from both families and report the gap, or treat a single family's verdict as one-sided. Swapping the drafter to Gemini 4 Carbon did not improve register (+0.03 under Claude judges), so do not expect a different vendor's drafter to remove the stock constructions an editor pass catches. (`gemini-drafter/RESULTS.md`)
