+++
id = "doom-planner--forked-children-share-their-parent-s-open"
kind = "gotcha"
title = "Forked children share their parent's open files, offset included"
source = "2026:doom-planner"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2011"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Forked children share their parent's open files, offset included.** A program that `fork()`s copies of
  itself (rollouts, snapshots, workers) and reads a file opened before the fork has one file description,
  and one `fseek` position, across every copy. Children loading data at the same moment read each other's
  bytes. In `doom-planner` that corrupted Doom's lump cache: about a third of the rollouts crashed in
  `R_CachePatchNum`, their result slots read as 0, and two identical runs diverged at the first decision.
  Read such files fully into memory (or reopen them in the child) before the first fork. A slot a child
  never writes should start as NaN, not 0, so a crash shows up instead of scoring as "nothing happened".
  (`doom-planner/src/host_main.c`, `wads_to_memory`)
