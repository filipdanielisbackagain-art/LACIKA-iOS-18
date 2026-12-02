# Codespaces and upstream build audit

**Status: source selection in progress; no image has been built.**

## Target and first upstream baseline

The project targets the Darwin 24 / iOS 18 generation. The public Apple XNU tag `xnu-11215.1.10` is available in `apple-oss-distributions/xnu` and is a suitable initial source baseline for the iOS 18.0 / Darwin 24.0 generation. It is a research baseline, not a Moto G60-ready kernel.

- Repository: https://github.com/apple-oss-distributions/xnu
- Tag: `xnu-11215.1.10`
- Tag README: https://github.com/apple-oss-distributions/xnu/blob/xnu-11215.1.10/README.md
- Tag README blob SHA observed during audit: `6f9f6df1b11f7b295b3559c17e59917840704f4a`
- Do not silently replace this tag with Apple's current `main`.

## HakiOS comparison

The public HakiOS repository is useful research, but its current `common` branch is not a drop-in build system for this project.

- Repository: https://github.com/oosexgang/hakios-xnu-kernel
- Branch: `common`
- Audited branch commit: `d07af09f92ab284d73f00969803dbda04d59b796`
- Its README identifies its kernel as XNU `xnu-12377.121.6`, for the Darwin 26/27 generation, not Darwin 24.
- Its documented Linux build uses clang 19+, LLVM Mach-O tools or theos, and an iPhoneOS 16.5 SDK. Its build configuration is tied to XNU 12377 and a BCM2837 machine configuration.
- Its porting guide describes Qualcomm phone ports and identifies SM7325/SM7350 as existing SoC starting points. The Moto G60 audit instead records `ro.soc.model=SM7150`, `ro.board.platform=sm6150`, and `SDMMAGPIE`. This is a material gap; do not copy a HakiOS device package or claim compatibility.

The HakiOS branch is therefore a source of design ideas and porting research only until its XNU version, patches, build scripts, device support and license obligations are reconciled with the Darwin 24 target.

## Codespaces environment

This repository now includes:

- `.devcontainer/devcontainer.json`: Ubuntu 24.04-based Codespaces environment.
- `scripts/codespaces-preflight.sh`: read-only inventory of host OS, CPU, memory, disk and available compiler/build tools.

When a Codespace is created, the preflight runs automatically. It does **not** install packages, download source, compile a kernel, create an image or touch a phone. Review its output before selecting any heavy build dependencies.

GitHub Codespaces runs a Linux container on a virtual machine. Machine sizes and included usage vary. A Codespace can host source inspection and Linux builds, but it does not provide Apple's Xcode or a macOS SDK by default.

Before a full kernel build, establish all of the following:

1. A reproducible Linux toolchain that actually supports the selected XNU 11215 source.
2. The exact SDK and external dependency versions permitted for the build.
3. Whether the selected linker can emit the required ARM64 Mach-O kernel layout.
4. A pinned build configuration for a generic ARM64/QEMU test target, separate from the Moto G60 target.
5. Disk and memory requirements measured on the chosen Codespaces machine.

Do not reuse HakiOS's XNU 12377-specific compiler patches, wrappers or SDK assumptions without testing them against XNU 11215. Do not download or commit proprietary iOS restore images, firmware, private keys or certificates.

## Staged build plan

1. **Source verification:** fetch the pinned XNU tag and record its immutable commit.
2. **Host preflight:** check Linux packages, compiler, linker, Python and available disk/memory.
3. **Non-device baseline:** attempt only the upstream-supported build/test path for the pinned source. Keep generic ARM64/QEMU experiments clearly separate from Moto G60 support.
4. **Artifact inspection:** verify file type, Mach-O architecture, build configuration, size and SHA-256. A kernel binary is not automatically a bootable disk image.
5. **Device work:** only after the boot chain, board description, loader and recovery plan are independently established.

## Release policy

GitHub Releases may eventually contain reproducible, validated project-built artifacts. Every asset must state its exact source revision, target, toolchain, build configuration, validation results and limitations. Do not publish placeholder files, empty disk images, proprietary Apple payloads or an untested artifact as a Moto G60 boot image.
