# Architecture

## Intended layers
1. Host tools: inspect the handset, validate configuration and prepare reproducible research environments.
2. Boot chain: understand the Motorola bootloader, any UEFI layer, image format and kernel handoff.
3. Platform bring-up: ARM64 exception level, memory map, timers, interrupt controller, CPU topology and device-tree/ACPI handoff as required by the verified boot architecture.
4. Kernel: adapt a verified Apple XNU revision only after confirming architecture and platform assumptions.
5. Drivers: implement and test device-specific hardware support using documented evidence.
6. Darwin userspace: investigate independently from kernel bring-up.
7. iOS compatibility: assess proprietary framework and service dependencies; a Darwin kernel is not a complete iOS installation.

## Design rules
- Separate generic platform code from devices/motorola/hanoip.
- Never copy drivers from unrelated Qualcomm SoCs without proving hardware compatibility.
- Record source revision, patch rationale, license and test evidence for every imported or modified component.
- Keep third-party source in separately licensed upstream checkouts.
- No subsystem is working merely because it compiles or has source files.

## Current boundary
This repository provides documentation, a device manifest, read-only inspection and configuration checks. It does not provide XNU platform code, a bootloader, drivers, userspace or a bootable artifact.
