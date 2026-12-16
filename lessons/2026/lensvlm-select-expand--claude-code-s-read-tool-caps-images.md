+++
id = "lensvlm-select-expand--claude-code-s-read-tool-caps-images"
kind = "gotcha"
title = "Claude Code's Read tool caps images at 2000 x 2000 px for every current model, below the API's 2576 px, and bills vision as `ceil(W/28) * ceil(H/28)` tokens"
source = "2026:lensvlm-select-expand"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1473"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Claude Code's Read tool caps images at 2000 x 2000 px for every current
  model, below the API's 2576 px, and bills vision as `ceil(W/28) *
  ceil(H/28)` tokens.** Both constants are in the CLI binary's model table
  (`image_limits`, `Me=28`). Keep a subagent's images under 2000 px on the long
  edge or it sees a resized copy, and remember that Sonnet 5 and Opus 5.5 share
  one limit, so a "higher fidelity" difference between them is perceptual.
  (`lensvlm-select-expand/RESULTS.md` Method)
