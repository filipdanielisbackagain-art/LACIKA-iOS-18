# Wi-Fi investigation

## Android-side findings

| Item | Observation |
|---|---|
| WLAN interface | `wlan0`, UP/LOWER_UP during audit |
| P2P interface | `p2p0`, present but down |
| Parent platform device | `18800000.qcom,icnss` |
| Parent platform driver | `icnss` |
| Loaded module name | `wlan` |
| Vendor module filename observed | `qca_cld3_wlan.ko` |
| Android driver version | `5.2.022.9Z` |
| Firmware version | `3.2.2.0.947.6` |
| Firmware hardware version string | `40090000` |
| Bands/channels | Android reported 2.4 GHz and 5 GHz channel entries in the current country configuration |

## What is and is not identified

The Android WLAN stack is present and its reported versions have been recorded. The exact WLAN chipset has **not** been identified. The ICNSS platform parent is a Qualcomm connectivity subsystem interface, not proof of the exact radio model. A module filename alone is not sufficient to identify the chip.

## XNU status

**Native XNU Wi-Fi: not implemented and not tested.**

The Android vendor module and its firmware cannot be assumed compatible with XNU. A native implementation would require exact chip identification, bus/interface details, firmware-loading requirements, interrupt/power sequencing, a suitable XNU networking integration and physical-device tests.

Do not copy proprietary firmware or bypass Android permission restrictions to obtain it. The audit used read-only, non-root inspection.
