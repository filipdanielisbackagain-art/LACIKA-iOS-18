# Roadmap

Statuses change only when backed by evidence.
1. [x] Establish repository structure, target manifest, safety rules and audit documentation.
2. [ ] Capture and verify Moto G60 identity, firmware, RAM and bootloader state.
3. [ ] Audit HakiOS architecture and exact upstream commit/license.
4. [ ] Verify an Apple XNU revision appropriate to the Darwin 24 research target.
5. [ ] Write ARM64 and Moto G60 boot-chain feasibility report.
6. [ ] Build an unmodified reproducible upstream baseline, if supported.
7. [ ] Define a non-destructive boot experiment and recovery plan.
8. [ ] Verify an initial kernel/platform boot, if technically feasible.
9. [ ] Bring up display, input and essential platform services incrementally.
10. [ ] Investigate Wi-Fi, audio, battery, charging, power and GPU independently.
11. [ ] Investigate Darwin userspace and legal restore-image constraints.
12. [ ] Evaluate additional device ports.

Not goals for the scaffold phase: fake bootable images, dummy drivers represented as functional, automatic flashing, or unsupported iOS/Metal claims.
