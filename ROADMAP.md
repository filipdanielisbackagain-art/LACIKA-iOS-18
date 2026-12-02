# Roadmap

Statuses change only when backed by evidence.

1. [x] Establish repository structure, target manifest, safety rules and audit documentation.
2. [x] Capture Android device identity, firmware, CPU/SoC properties, memory and selected hardware observations.
3. [x] Record initial GPU, Wi-Fi, display/touch, battery and Android audio-route findings.
4. [x] Select and document the initial Apple XNU `xnu-11215.1.10` Darwin 24 / iOS 18.0 research baseline.
5. [x] Audit the current HakiOS `common` branch and document its XNU 12377 / Darwin 26-27 mismatch with this target.
6. [x] Document Codespaces/Linux toolchain constraints and staged artifact validation policy.
7. [ ] Verify the immutable XNU tag commit, source dependencies and license/provenance before importing source.
8. [ ] Audit bootloader state, boot chain and exact kernel handoff (without unlocking or flashing).
9. [ ] Verify ARM64 machine/platform configuration and identify the Moto G60 SoC/board integration gap.
10. [ ] Establish a reproducible Linux toolchain for the selected XNU 11215 baseline.
11. [ ] Build an unmodified reproducible generic ARM64/QEMU baseline, if supported.
12. [ ] Inspect and checksum any generated kernel/loader artifacts; do not mislabel a kernel as a disk image.
13. [ ] Write ARM64 and Moto G60 boot-chain feasibility report.
14. [ ] Define a non-destructive boot experiment and recovery plan.
15. [ ] Verify an initial kernel/platform boot, if technically feasible.
16. [ ] Bring up display, input and essential platform services incrementally.
17. [ ] Identify the exact WLAN chipset and investigate native XNU networking support.
18. [ ] Investigate native GPU support independently; Metal is a separate, unimplemented research track.
19. [ ] Investigate battery, charging, power, thermal and button support.
20. [ ] Resume audio component investigation (temporarily deferred).
21. [ ] Investigate Darwin userspace and legal restore-image constraints.
22. [ ] Evaluate additional device ports.

Not goals for the scaffold phase: fake bootable images, dummy drivers represented as functional, automatic flashing, or unsupported iOS/Metal claims.
