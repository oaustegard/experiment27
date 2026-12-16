+++
id = "inkling-fact-forwarding--set-task-difficulty-dev-split-before-comparing"
kind = "method"
title = "Set the task difficulty on a dev split before comparing methods, or every arm scores 100%"
source = "2026:inkling-fact-forwarding"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:36"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
- **Set the task difficulty on a dev split before comparing methods, or every arm scores 100%.** Inkling 2 Mini answered "which candidate meets all the
  requirements" correctly in 100% of samples at 17K tokens when the requirements were stated as sentences, however many (4 or 8) and however many decoys. It
  dropped to 90.6% and then 68.0% only when each candidate's facts were scattered across the document (8 then 12 candidates, 48 then 96 facts). Pick the
  lowest level with clear headroom, on dev, before the registered run. (`inkling-fact-forwarding/RESULTS.md` Finding 6)
