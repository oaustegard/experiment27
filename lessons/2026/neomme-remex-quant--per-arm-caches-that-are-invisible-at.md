+++
id = "neomme-remex-quant--per-arm-caches-that-are-invisible-at"
kind = "gotcha"
title = "Per-arm caches that are invisible at 1.6M tokens are an OOM at 3M"
source = "2026:neomme-remex-quant"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3290"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Per-arm caches that are invisible at 1.6M tokens are an OOM at 3M.** Arm
  objects kept in a list keep their decoded float32 matrix and codec caches
  alive; on ShiftProject each remex arm held 1.9 GB and the bench died with
  exit 137 at the third. Release explicitly after each arm (`_release()`), and
  read exit 137 in a background task's output as OOM, not as a harness kill.
  (`neomme-remex-quant/ERRORS.md` #3)
