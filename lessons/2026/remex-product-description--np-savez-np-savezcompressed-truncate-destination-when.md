+++
id = "remex-product-description--np-savez-np-savezcompressed-truncate-destination-when"
kind = "gotcha"
title = "`np.savez`/`np.savez_compressed` truncate the destination when they open it, before writing"
source = "2026:remex-product-description"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1402"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`np.savez`/`np.savez_compressed` truncate the destination when they
  open it, before writing.** Overwriting a checkpoint or index in place and
  being killed mid-write leaves 0 bytes and no old copy (a 109 MB file, SIGKILL
  at 150 ms). Write to a temporary name in the same directory, then
  `os.replace`; give the temporary name a `.npz` suffix or NumPy appends one.
  The same holds for any `open(path, "wb")` writer. `_lib/pipeline.save_json`
  already does this for JSON. (`remex-product-description/bug-triage.md` B-02)
