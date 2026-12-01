# Hardware compatibility matrix

All features are unverified unless accompanied by linked test evidence.

| Subsystem | Target | Status | Evidence required |
|---|---|---|---|
| Boot chain | Motorola bootloader / HakiOS | Not tested | Exact boot contract and logs |
| XNU | Verified ARM64 Darwin 24-compatible revision | Not implemented | Source audit and reproducible build |
| Display | Moto G60 panel path | Not tested | Panel identification and visible output |
| Touch | Device touch controller | Not tested | Input and multitouch test |
| Buttons | Power and volume | Not tested | Repeatable event logs |
| Battery | Fuel-gauge telemetry | Not tested | Voltage, temperature, capacity, status |
| Charging | Charger/USB power path | Not tested | Safe state-transition test |
| Wi-Fi | Exact WLAN chipset and firmware | Not tested | Chip identification and network test |
| Bluetooth | Project policy | Disabled by design | Confirm no init/service registration |
| Audio | Codec, amplifier and routing | Not tested | Playback and microphone capture |
| GPU | Adreno 618 | Not tested | Documented rendering test |
| Metal | Compatibility research | Not implemented | API coverage and workload evidence |
| Darwin userspace | Compatible userspace | Not implemented | Boot logs and service validation |
| iOS 18 environment | Proprietary platform integration | Not implemented | Legal/technical feasibility and device validation |

Statuses: Not implemented, Not tested, In progress, Partially working, Working, Broken, Disabled by design.
A compile is not proof of hardware function. Working requires repeatable steps, exact device/firmware, logs and tested commit.
