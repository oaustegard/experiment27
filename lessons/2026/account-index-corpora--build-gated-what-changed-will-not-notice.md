+++
id = "account-index-corpora--build-gated-what-changed-will-not-notice"
kind = "gotcha"
title = "A build gated on \"what changed\" will not notice that its own configuration changed"
source = "2026:account-index-corpora"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2987"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A build gated on "what changed" will not notice that its own configuration
  changed.** The account index skips every step when no repo's `pushed_at` has
  moved, which is what makes a quiet run cheap — so a dispatch that turns a new
  corpus on hits the early exit and reports success having rebuilt nothing. Any
  content-derived skip check has to diff the *build settings* alongside the
  inputs. Same shape one layer down: in a sharded build, three processes rebuild
  the corpus independently and match rows by content hash, so a setting passed
  as a per-job flag rather than carried in the shared plan artifact does not
  error when it diverges — it silently re-encodes everything.
  (`account-index-corpora/RESULTS.md`)
