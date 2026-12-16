+++
id = "haiku-cc--building-one-large-system-cheap-agent-swarm"
kind = "method"
title = "Building one large system with a cheap-agent swarm: gate, queue and container lessons"
source = "2026:haiku-cc"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5994"
section = "Not done"
tags = []
supersedes = []
+++
### Building one large system with a cheap-agent swarm: gate, queue and container lessons

`haiku-cc` — 1,436 Haiku 5.5 workers built a C11 compiler to 38,451/38,451 tests behind a serial
no-regression merge gate, on a hub container and three sibling containers. Each item below
cost hours before it was fixed. (`haiku-cc/RESULTS.md`)
- **Refresh the whole cluster after a merge, or the swarm farms ghosts.** The gate re-ran
  at most 20 tests of a cluster. One merge fixed the QuickJS build, about 3,900 QuickJS tests
  stayed FAIL in the gate's known state, and about 100 workers were launched on tests that
  already passed. After every merge, re-run every known-failing member of the merged
  cluster. (`haiku-cc/swarm/merge.py` `recheck_clusters`)
- **A test that stops running is not a regression.** A skip-list commit made 42 tests
  "newly failing" and 27 good patches were rejected for them. Drop a skipped or removed
  test from the known state instead of comparing against it. (`haiku-cc` Finding 7)
- **Sample every cheap suite in every node's gate, not only the node's partition.** A hub
  merge broke a test only sibling s1 ran; s1's gate then rejected 57 of 63 candidates for
  "regressing" it and stopped. Exclude only the expensive whole-program builds.
  (`haiku-cc` Finding 8)
- **In a shared tree, conflicts are the largest loss; make them rebase tasks and remove
  their cause.** 176 hub rejections were conflicts. Hand a conflicted diff to the next
  worker as a rebase task and do not count it as a failed attempt (77 merges from 131
  rebase workers). Shared registry files (lists of builtins, keywords, mixins) are conflict
  hot spots: every fix appends to them. Self-registering modules, where a new entry is a
  new file, removed that; the failure review traced at least 58 of 128 conflicts to such
  lists. Do not shard a fully concrete signature either: the shards write the same fix.
  (`haiku-cc/hcc/registry.py`)
- **Conflict nearness is only worth computing where the diffs do not exist yet.** Replaying
  536 commits onto stale bases, changed lines within 3 of each other caught every textual
  conflict (file overlap flags about twice as many patches), and git's trial merge gives
  the same answer for free once a diff exists. At dispatch, a test failure's signature
  predicted nothing about which files a worker would touch. A rebase task's files are
  known: 72% of rebases launched beside a live worker editing them conflicted again, 9%
  otherwise, so hold those. The number of merges during a worker's run is the other
  lever: 4% conflicted at 1 to 5 merges, 80% at 21 to 60. (`nearness-lanes`,
  `swarming-to-green` `nearness.py`)
- **Parallelism has two dimensions: agents per container and containers.** When each
  worker compiles and runs tests, one container's 4 vCPU caps the swarm however the
  workers are launched; the hub ran about 8 hours at load 10 to 22. Plan sibling
  sessions (`create_session`, each its own container) from the start and give each a
  partition of the work. (`haiku-cc` Finding 9)
- **Every per-worker artefact needs a delete at reap time.** Worker scratch in
  `/tmp/<task id>/` (up to 170 MB each) filled the disk after about 680 workers, and the
  symptom was the loop failing on `git worktree add`: a full disk looks like a git error.
  Delete worktrees, scratch and caches when a worker is reaped, and check `df` at every
  check-in. (`haiku-cc` Finding 10)
- **A sampled gate needs a full measurement before anyone believes the count, and every
  suite must be in some refresh.** The gate re-ran a sample of passing tests. When the queue
  drained, 45 merges had landed since the last full refresh; the end-of-run measurement found
  an enum change that took the hcc-built TinyCC from 333 to 35 passing, and Mbed TLS failing
  3,340 of 11,970 tests since a merge 14 hours earlier, because no late round dispatched or
  refreshed it. Refresh when the queue drains, keep one full refresh spanning every suite
  whatever the partitions, and run the project's unit tests in the gate. (`haiku-cc` Finding 3)
- **Bisect a long regression range k-ary in parallel worktrees, with a short run limit.**
  212 commits, a program that hangs when bad: 3 probes per round in separate worktrees and a
  30 s limit instead of the driver's 300 s found the culprit in 6 minutes; the serial bisect
  had spent more than 10 minutes on its first step. (`haiku-cc/RESULTS.md` Log, final measurement)
- **Fan the final measurement out, and pin the commit only after the last fix.** One
  container needed about 2 hours for all suites (one driver runs its programs serially at
  load 1), and two serial measurements were abandoned when fixes landed. Three sibling
  sessions set up early, sent the sha when it was final, measured a share each and pushed
  JSON to a branch: about 15 minutes per full measurement. (`haiku-cc` Finding 3)
- **A tail the harness created looks like a capability limit.** The queue parks a test
  after 3 attempts without a merge, and attempts wasted by harness faults (stale state,
  skip-as-regression, conflicts) counted. Of 33 clusters no node dispatched any more, 23
  already passed and Haiku solved the other 10. After fixing a harness fault, set an
  attempt epoch so earlier attempts stop counting toward parking, and re-check parked tests
  at the current base. (`haiku-cc/swarm/queue.py` `SWARM_ATTEMPT_EPOCH`)
- **Check the cheap model on the tail before escalating, and sample the tail at the
  current base.** On 54 failing compiler clusters graded in isolation, Sonnet 5.5 cost about
  7× Haiku 5.5 per solve, and every cluster only Sonnet solved was later fixed by Haiku
  workers given the whole feature. A comparison drawn from a live swarm's failing set
  saturates, because the swarm fixes its own tail while the comparison runs; 14 of 18
  "Haiku failed it" clusters were already fixed at the pinned base. Sample the abandoned
  tail and base-check each cluster first. (`haiku-cc/analysis/escalation.py`)
- **PyPy for large inputs only, chosen per input.** PyPy ran the pure-Python compiler 2.1×
  faster on large translation units and 1.8× slower on small tests. Dispatch per input (a
  size threshold, 200 KB there), keep per-worktree paths out of cache keys, and pin the
  code to Python 3.11 syntax, the newest PyPy supports, with a gate that byte-compiles under
  PyPy. (`haiku-cc/tests/bin/hcc-auto`, `hcc-pycheck`)
