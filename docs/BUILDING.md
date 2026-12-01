# Building

## Current state
There is no kernel build target in this scaffold because no verified XNU revision, Motorola platform port or supported toolchain has been selected. Repository utilities do not produce a bootable image.

## Validate configuration
Requires Python 3.11+: python scripts/validate_config.py

## Inspect a connected device
Enable USB debugging, connect and authorize the handset: python scripts/inspect_device.py

This is read-only. The report is written locally to build/device-report.txt. Review it before sharing.

## Future kernel build
Do not invent a build command. After verifying the exact XNU/HakiOS revision and platform instructions, document pinned toolchain, dependencies, environment, commands, outputs and reproducibility checks.
