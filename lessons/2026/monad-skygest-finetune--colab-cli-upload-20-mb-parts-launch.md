+++
id = "monad-skygest-finetune--colab-cli-upload-20-mb-parts-launch"
kind = "gotcha"
title = "Colab CLI: upload in 20 MB parts, launch with `Popen`, and download as results land"
source = "2026:monad-skygest-finetune"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1963"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Colab CLI: upload in 20 MB parts, launch with `Popen`, and download as results land.** `colab upload` of a
  90 MB file failed with HTTP 500 where 20 MB parts went through. `colab exec` of a script that starts a long job and
  then waits timed out or lost its connection and the job never started; `subprocess.Popen(cmd, shell=True,
  start_new_session=True)` with the script returning at once worked every time. `colab console` output came back
  empty about half the time; `colab exec` printing `subprocess.run(...).stdout` was reliable. A local loop that
  downloads each result file as it appears kept everything when the VM was later reclaimed (the entry above on idle
  Colab VMs applies). (`monad-skygest-finetune/RESULTS.md`, Log)
