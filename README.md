# LACIKA-iOS-18

**Experimental Darwin/XNU platform research for Motorola hardware.**

LACIKA-iOS-18 investigates an authentic Apple Darwin/XNU kernel and, subject to technical and legal feasibility, an iOS 18-generation environment on the Motorola Moto G60 (XT2135-2, hanoip).

> **Current status: research scaffold.** This repository does not yet contain a ported XNU kernel, working device drivers, a bootloader implementation or a bootable iOS image.

This is not an Android launcher, theme, emulator or Android ROM. A successful XNU kernel boot would not by itself mean iOS userspace is working.

## Primary target

| Item | Target |
|---|---|
| Device | Motorola Moto G60 |
| Model | XT2135-2 |
| Codename | hanoip |
| SoC | Qualcomm Snapdragon 732G / SM7150-AC (verify) |
| GPU | Qualcomm Adreno 618 |
| RAM | 6 GB configuration |
| Android baseline | Android 12 |
| Reported firmware | S2RIS32.32-20-9-9-2-3 |
| Architecture | ARM64 |
| OS research target | Darwin 24 / iOS 18 generation |
| Bluetooth | Disabled by project policy |

All target values must be confirmed on the exact handset.

## Development host

- Windows 10 or Windows 11 for project management and device inspection.
- Git, Python 3.11+, Android SDK Platform Tools (ADB and Fastboot).
- A supported Linux environment may be required by the selected XNU/HakiOS toolchain. WSL2 is possible, not guaranteed.

## Documentation

- [Requirements](REQUIREMENTS.md)
- [Architecture](ARCHITECTURE.md)
- [Roadmap](ROADMAP.md)
- [Safety and recovery](docs/SAFETY.md)
- [Build and inspection guide](docs/BUILDING.md)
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

- [Apple XNU source](https://github.com/apple-oss-distributions/xnu)
- [HakiOS reference project](https://github.com/oosexgang/hakios-xnu-kernel)

Audit exact revisions, supported architectures, build instructions and licenses before importing source. Do not assume a source revision supports Darwin 24 or this Qualcomm platform without evidence.

## Safety

- Prefer read-only inspection and RAM-only experiments.
- `fastboot boot` is a desired test path, **not confirmed support**. Verify the bootloader, image format and boot chain first.
- Never automatically unlock, flash, erase, format or repartition the handset.
- Keep a tested stock recovery path.
- Do not redistribute proprietary Apple firmware, restore images, private keys, certificates or copyrighted iOS binaries.

**Honest status:** This repository does not claim successful kernel compilation, boot, graphics acceleration, Wi-Fi, audio, battery reporting, charging, touch input, Metal support or iOS userspace operation.
