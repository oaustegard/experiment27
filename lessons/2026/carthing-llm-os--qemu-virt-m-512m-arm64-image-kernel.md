+++
id = "carthing-llm-os--qemu-virt-m-512m-arm64-image-kernel"
kind = "gotcha"
title = "QEMU `virt` with `-m 512M` and an arm64 `Image` on `-kernel` puts its device tree blob (DTB) at `0x48000000`"
source = "2026:carthing-llm-os"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:755"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **QEMU `virt` with `-m 512M` and an arm64 `Image` on `-kernel` puts its device tree blob (DTB) at `0x48000000`.**
  A file loaded there with `-device loader` makes QEMU refuse to start ("Some ROM regions are overlapping"). At 512 MB,
  RAM runs `0x40000000`–`0x60000000`; data at `0x50000000` loads cleanly. Other RAM sizes were not checked.
  (`carthing-llm-os/Makefile`)
