# Hardware compatibility matrix

This matrix separates Android-side hardware observations from native XNU support. Android detection is not evidence that a component works under Darwin.

| Subsystem | Android-side audit | Native XNU status | Evidence still required |
|---|---|---|---|
| Boot chain | Not audited | Not tested | Exact bootloader state, image format and kernel handoff |
| XNU | ARM64 device identified | Not implemented | Compatible source revision, platform port and reproducible build |
| CPU / SoC | 8 logical CPUs; SM7150 / sm6150 / SDMMAGPIE properties | Not implemented | Exact silicon variant, memory map, interrupts, timers and SMP bring-up |
| RAM | 5,779,244 kB MemTotal reported | Not implemented | Reserved-memory map and XNU allocator integration |
| Display | 1080 × 2460 reported | Not implemented | Exact panel/controller, initialization and visible output |
| Touch | ILITEK_TDDI label; 10 slots | Not implemented | Exact controller/interface and input test |
| Buttons | Android input devices observed | Not implemented | GPIO/PMIC path and event test |
| Battery | Android fuel-gauge telemetry collected | Not implemented | Exact gauge, bus and XNU telemetry integration |
| Charging | USB charging state observed | Not implemented | Charger IC, safe power-state integration and tests |
| Wi-Fi | Android WLAN stack/driver/firmware versions recorded; exact chip unknown | Not implemented | Exact WLAN chip, interface, firmware requirements and network test |
| Bluetooth | Project policy | Disabled by design | Keep disabled; do not add service registration |
| Audio | Android routes found; codec unknown; investigation deferred | Not implemented | Codec/amplifier identification, bus and playback/capture test |
| GPU | Adreno 618; Android reports GLES 3.2 | Not implemented | Native GPU bring-up, firmware and rendering test |
| Metal | No implementation | Not implemented | Genuine API/driver implementation and workload evidence |
| Darwin userspace | Not tested | Not implemented | Userspace feasibility, boot logs and service validation |
| iOS 18 environment | Not tested | Not implemented | Technical/legal feasibility and device validation |

Statuses: Not implemented, Not tested, In progress, Partially working, Working, Broken, Disabled by design, Temporarily deferred.

A compile is not proof of hardware function. “Working” requires repeatable steps, exact device/firmware, logs and a tested commit.
