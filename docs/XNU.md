# XNU source audit

## Selected research baseline

- Repository: https://github.com/apple-oss-distributions/xnu
- Initial tag: `xnu-11215.1.10`
- Tag README: https://github.com/apple-oss-distributions/xnu/blob/xnu-11215.1.10/README.md
- Tag README blob SHA observed during audit: `6f9f6df1b11f7b295b3559c17e59917840704f4a`
- Intended mapping: Darwin 24.0 / iOS 18.0 generation.

This is a pinned starting point for source research, not a device-ready kernel and not proof that the stock Apple build can target a Moto G60. Keep the tag explicit; do not silently substitute the repository's current `main` branch.

## HakiOS comparison

Reference repository: https://github.com/oosexgang/hakios-xnu-kernel

Audited branch: `common`, commit `d07af09f92ab284d73f00969803dbda04d59b796`.

Its README identifies its kernel as XNU `xnu-12377.121.6` for Darwin 26/27. Its documented Linux build and overlays are tailored to that newer source generation. It is not a drop-in porting layer for the Darwin 24 baseline.

HakiOS documents existing Qualcomm SoC starting points SM7325 and SM7350. Our Android audit records Moto G60 values `ro.soc.model=SM7150`, `ro.board.platform=sm6150`, and machine `SDMMAGPIE`. This is a material platform gap. The precise SoC variant and complete board description still need verification.

## Required work before integration

Record and verify:
1. Immutable commit SHA behind the selected XNU tag.
2. Darwin/iOS version mapping and source provenance.
3. Supported ARM64 machine/platform configuration in this source revision.
4. Exact compiler, SDK, Mach-O linker and generated-tool dependencies.
5. Required source dependencies and their licenses.
6. Differences between XNU 11215 and HakiOS's XNU 12377 patches and helper tools.
7. Whether a generic ARM64/QEMU baseline can be built independently of Moto G60 support.

XNU source alone does not provide the complete iOS userspace, proprietary drivers, platform firmware, Apple signing infrastructure or the Motorola boot chain.

See [Codespaces build audit](CODESPACES_BUILD_AUDIT.md) before attempting a build.
