# Roadmap

Statuses change only when backed by evidence.

1. [x] Establish repository structure, target manifest, safety rules and audit documentation.
2. [x] Capture Android device identity, firmware, CPU/SoC properties, memory and selected hardware observations.
3. [x] Record initial GPU, Wi-Fi, display/touch, battery and Android audio-route findings.
4. [x] Select and document the initial Apple XNU `xnu-11215.1.10` Darwin 24 / iOS 18.0 research baseline.
5. [x] Audit the current HakiOS `common` branch and document its XNU 12377 / Darwin 26-27 mismatch with this target.
6. [x] Document Codespaces/Linux toolchain constraints and staged artifact validation policy.
7. [x] Add an Ubuntu 24.04 Codespaces container and read-only host preflight script.
8. [ ] Verify the immutable XNU tag commit, source dependencies and license/provenance before importing source.
9. [ ] Audit bootloader state, boot chain and exact kernel handoff (without unlocking or flashing).
10. [ ] Verify ARM64 machine/platform configuration and identify the Moto G60 SoC/board integration gap.
11. [ ] Establish a reproducible Linux toolchain for the selected XNU 11215 baseline.
12. [ ] Build an unmodified reproducible generic ARM64/QEMU baseline, if supported.
13. [ ] Inspect and checksum any generated kernel/loader artifacts; do not mislabel a kernel as a disk image.
14. [ ] Write ARM64 and Moto G60 boot-chain feasibility report.
15. [ ] Define a non-destructive boot experiment and recovery plan.
16. [ ] Verify an initial kernel/platform boot, if technically feasible.
17. [ ] Bring up display, input and essential platform services incrementally.
18. [ ] Identify the exact WLAN chipset and investigate native XNU networking support.
19. [ ] Investigate native GPU support independently; Metal is a separate, unimplemented research track.
20. [ ] Investigate battery, charging, power, thermal and button support.
21. [ ] Resume audio component investigation (temporarily deferred).
22. [ ] Investigate Darwin userspace and legal restore-image constraints.
23. [ ] Evaluate additional device ports.

Not goals for the scaffold phase: fake bootable images, dummy drivers represented as functional, automatic flashing, or unsupported iOS/Metal claims.
