+++
id = "carthing-llm-os--qemu-can-rehearse-u-boot-booti-handover"
kind = "gotcha"
title = "QEMU can rehearse a U-Boot `booti` handover for a bare-metal arm64 kernel"
source = "2026:carthing-llm-os"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:759"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **QEMU can rehearse a U-Boot `booti` handover for a bare-metal arm64 kernel.** Give the kernel an arm64 Linux
  `Image` header and pass the raw binary to `-kernel`: QEMU enters it at EL1 (the OS privilege level) by default, or
  at EL2 (the hypervisor level, where U-Boot leaves a board) with `-M virt,virtualization=on`. Firmware calls (PSCI,
  used to start the other cores) then go through `hvc` at EL1 and `smc` at EL2. (`carthing-llm-os/src/boot.S`,
  `carthing-llm-os/src/smp.c`)
