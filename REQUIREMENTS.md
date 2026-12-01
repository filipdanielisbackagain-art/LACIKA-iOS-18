# Requirements

## Primary handset target
- Motorola Moto G60; required model XT2135-2; codename hanoip.
- Target RAM: 6 GB.
- Android baseline for initial inspection: Android 12.
- Reported firmware target: S2RIS32.32-20-9-9-2-3.
- SoC target: Qualcomm Snapdragon 732G / SM7150-AC; GPU: Adreno 618; ARM64.

These are project constraints supplied by the owner. Confirm them on the physical handset using device properties, bootloader information and trusted device-tree/kernel sources.

## Host
- Windows 10 or Windows 11.
- Git and Python 3.11+.
- Android SDK Platform Tools: ADB and Fastboot.
- USB data cable and functioning host USB drivers.
- Linux, native or WSL2, if required by the verified upstream toolchain.

Windows is a supported management/inspection host, not a claim that the complete low-level toolchain builds natively on Windows.

## Boot
- Investigate the exact boot chain before designing an image.
- Prefer temporary fastboot boot only if the bootloader and image format support it.
- Never automatically unlock, flash, erase, format or repartition.
- Keep Android recovery and a tested recovery route available.

## Functional goals, not current claims
Display, touchscreen, power/volume buttons, battery telemetry, charging state, Wi-Fi, audio and Adreno 618 graphics are research goals. Bluetooth is disabled by design. Metal compatibility is exploratory and must not be described as native Apple Metal support without a genuine implementation and tests.

## Provenance
Use genuine publicly available Apple XNU source and preserve its license notices. iOS contains proprietary components; do not redistribute proprietary restore images, firmware, keys, certificates or binaries.
