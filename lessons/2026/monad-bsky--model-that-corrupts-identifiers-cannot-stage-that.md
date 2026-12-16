+++
id = "monad-bsky--model-that-corrupts-identifiers-cannot-stage-that"
kind = "gotcha"
title = "A model that corrupts identifiers cannot be the stage that restates the request"
source = "2026:monad-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2566"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A model that corrupts identifiers cannot be the stage that restates the
  request.** Fine-tuned Monad mangles handles inside its own `<think>` trace
  (`simonwillison.net` → `simanwillander.net`) before any structured output is
  produced, so an english → small-model → router pipeline hands the router a
  corrupted string to copy faithfully. Check whether a proposed rewriter
  preserves literals before designing around it. (`monad-bsky/RESULTS.md`)
