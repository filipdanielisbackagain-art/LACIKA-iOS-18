# Building

## Current state

The repository is a research scaffold. No Moto G60 XNU kernel, loader, device image or bootable artifact has been built. Do not create a placeholder `.img`.

The first source baseline is Apple XNU tag `xnu-11215.1.10` (Darwin 24.0 / iOS 18.0 generation). See [XNU source audit](XNU.md) and [Codespaces build audit](CODESPACES_BUILD_AUDIT.md).

## Validate repository configuration

Requires Python 3.11+:

```bash
python scripts/validate_config.py
```

## Inspect a connected device

Enable USB debugging, connect and authorize the handset:

```bash
python scripts/inspect_device.py
```

This is read-only. The report is written locally to `build/device-report.txt`. Review it before sharing.

## Planned Codespaces workflow

Codespaces is a Linux development environment, not a macOS/Xcode environment. A full XNU build must not be attempted until the Linux compiler, Mach-O linker, SDK headers and external dependencies are pinned and checked against XNU 11215.

Planned order:

1. Verify the pinned XNU source and its immutable commit.
2. Run a host preflight for OS, packages, compiler, linker, Python, memory and free disk.
3. Build or test a generic ARM64/QEMU baseline only if the selected source and toolchain support it.
4. Inspect the resulting kernel binary and record its format, architecture, build configuration and SHA-256.
5. Develop Moto G60 board and boot support separately, after the boot contract and recovery plan are documented.

HakiOS's current Linux build instructions target its XNU 12377 code and must not be assumed compatible with XNU 11215.

## Artifact and release rules

A kernel binary, EFI loader, filesystem image and phone boot image are different artifacts. Name and document the actual format produced; do not rename a kernel binary to `.img`.

Only attach an artifact to a GitHub Release after reproducible build and inspection. Include source revision, toolchain, target, build configuration, validation logs and limitations. A generic/QEMU artifact must never be described as a Moto G60 boot image.
