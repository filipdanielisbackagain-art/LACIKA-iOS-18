# Roadmap

Statuses change only when backed by evidence.

1. [x] Establish repository structure, target manifest, safety rules and audit documentation.
2. [x] Capture Android device identity, firmware, CPU/SoC properties, memory and selected hardware observations.
3. [x] Record initial GPU, Wi-Fi, display/touch, battery and Android audio-route findings.
4. [ ] Audit bootloader state, boot chain and exact kernel handoff (without unlocking or flashing).
5. [ ] Audit HakiOS architecture and exact upstream commit/license.
6. [ ] Verify an Apple XNU revision appropriate to the Darwin 24 research target and its ARM64 support assumptions.
7. [ ] Write ARM64 and Moto G60 boot-chain feasibility report.
8. [ ] Build an unmodified reproducible upstream baseline, if supported.
9. [ ] Define a non-destructive boot experiment and recovery plan.
10. [ ] Verify an initial kernel/platform boot, if technically feasible.
11. [ ] Bring up display, input and essential platform services incrementally.
12. [ ] Identify the exact WLAN chipset and investigate native XNU networking support.
13. [ ] Investigate native GPU support independently; Metal is a separate, unimplemented research track.
14. [ ] Investigate battery, charging, power, thermal and button support.
15. [ ] Resume audio component investigation (temporarily deferred).
16. [ ] Investigate Darwin userspace and legal restore-image constraints.
17. [ ] Evaluate additional device ports.

Not goals for the scaffold phase: fake bootable images, dummy drivers represented as functional, automatic flashing, or unsupported iOS/Metal claims.
