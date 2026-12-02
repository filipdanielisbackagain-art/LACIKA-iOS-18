# LACIKA-iOS-18

**Experimental Darwin/XNU platform research for Motorola hardware.**

LACIKA-iOS-18 investigates the feasibility of bringing an authentic Apple Darwin/XNU kernel and, subject to major technical and legal constraints, an iOS 18-generation environment to the Motorola Moto G60 (XT2135-2, `hanoip`).

> **Current status: research scaffold with an initial Android hardware audit and a pinned Darwin 24 source baseline.** This repository does not contain a ported XNU kernel, working device drivers, a bootloader implementation or a bootable iOS image.

This is not an Android launcher, theme, emulator or Android ROM. A successful XNU kernel boot would not by itself mean iOS userspace is working.

## Primary target

| Item | Observed / target value |
|---|---|
| Device | Motorola Moto G60 |
| Model | XT2135-2 |
| Codename | hanoip |
| Android baseline | Android 12 / SDK 31 |
| Firmware fingerprint | `motorola/hanoip_retailenq/hanoip:12/S2RIS32.32-20-9-9-2-3/...` |
| Firmware build | S2RIS32.32-20-9-9-2-3 |
| CPU architecture | ARM64; 8 logical CPUs reported |
| SoC properties | `ro.soc.model=SM7150`; `ro.board.platform=sm6150`; machine `SDMMAGPIE` |
| GPU | Qualcomm Adreno 618; Android reports OpenGL ES 3.2 |
| Memory | Approximately 5.51 GiB reported by `/proc/meminfo`; device configuration marketed as 6 GB |
| Display | 1080 × 2460 reported by Android |
| OS research target | Darwin 24 / iOS 18 generation |

The exact silicon part, WLAN chipset, display panel/controller, audio codec and several board-level components remain unidentified. See the [hardware audit](docs/HARDWARE_AUDIT.md) and [device evidence folder](devices/motorola/hanoip/hardware/README.md).

## Hardware audit

- [Hardware audit summary](docs/HARDWARE_AUDIT.md)
- [Raw/normalized Android audit data](devices/motorola/hanoip/hardware/android-audit.json)
- [Wi-Fi investigation](devices/motorola/hanoip/hardware/wifi.md)
- [GPU investigation](devices/motorola/hanoip/hardware/gpu.md)
- [Display and touch](devices/motorola/hanoip/hardware/display-touch.md)
- [CPU and SoC](devices/motorola/hanoip/hardware/cpu-soc.md)
- [Battery and power](devices/motorola/hanoip/hardware/power-battery.md)
- [Audio — temporarily deferred](devices/motorola/hanoip/hardware/audio-deferred.md)

**Important:** “Detected” or “confirmed” in these reports means observed through the stock Android 12 system on the target handset. It does not mean that XNU has a driver for the component or that the component works under LACIKA-iOS-18.

## Development host

- Windows 10 or Windows 11 for project management and device inspection.
- Git, Python 3.11+, Android SDK Platform Tools (ADB and Fastboot).
- GitHub Codespaces/Linux is being evaluated for reproducible source builds. It does not provide Apple's Xcode/macOS SDK by default; see the [Codespaces build audit](docs/CODESPACES_BUILD_AUDIT.md).

## Documentation

- [Requirements](REQUIREMENTS.md)
- [Architecture](ARCHITECTURE.md)
- [Roadmap](ROADMAP.md)
- [Safety and recovery](docs/SAFETY.md)
- [Build and inspection guide](docs/BUILDING.md)
- [Codespaces and upstream build audit](docs/CODESPACES_BUILD_AUDIT.md)
- [XNU source audit](docs/XNU.md)
- [Boot-chain investigation](docs/BOOT.md)
- [Driver development plan](docs/DRIVERS.md)
- [Hardware compatibility matrix](docs/COMPATIBILITY.md)
- [Graphics and Metal research](docs/GRAPHICS.md)
- [Darwin/iOS userspace feasibility](docs/USERSPACE.md)
- [Porting to other devices](docs/PORTING.md)
- [Third-party provenance](docs/THIRD_PARTY_LICENSES.md)

## Tools

Validate device manifests:

```bash
python scripts/validate_config.py
```

Inspect one connected, authorized Android device (read-only):

```bash
python scripts/inspect_device.py
```

The generated report is local and may contain device-identifying information. Review it before sharing.

## Upstream references

- [Apple XNU source — Darwin 24 baseline tag](https://github.com/apple-oss-distributions/xnu/tree/xnu-11215.1.10)
- [HakiOS reference project](https://github.com/oosexgang/hakios-xnu-kernel)

HakiOS is a useful research reference, but its currently audited branch targets XNU 12377 / Darwin 26-27 and does not directly match this project's Darwin 24 baseline or the Moto G60 SoC. See the source audit before using any of its code.

## Safety

- Prefer read-only inspection and RAM-only experiments.
- `fastboot boot` is a desired test path, **not confirmed support**. Verify the bootloader, image format and boot chain first.
- Never automatically unlock, flash, erase, format or repartition the handset.
- Keep a tested stock recovery path.
- Do not redistribute proprietary Apple firmware, restore images, private keys, certificates or copyrighted iOS binaries.

**Honest status:** No kernel compilation or boot has been demonstrated. No native XNU Wi-Fi, GPU, display, touch, audio, battery or charging driver is implemented. No Metal support or iOS userspace operation is claimed.
