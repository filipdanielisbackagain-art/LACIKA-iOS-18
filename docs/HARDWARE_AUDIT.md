# Moto G60 hardware audit

**Target:** Motorola Moto G60, XT2135-2, codename `hanoip`  
**Android baseline:** Android 12, SDK 31  
**Firmware:** `S2RIS32.32-20-9-9-2-3`  
**Method:** read-only ADB inspection of the stock Android system.

## Interpretation

This report records what Android exposed on the handset. It is a hardware inventory, not a driver implementation or an XNU compatibility result. “Confirmed” means the Android-side observation was returned by the device; it does not mean the same feature works under Darwin/XNU.

## Summary

| Subsystem | Android-side observation | Audit status | Native XNU status |
|---|---|---|---|
| CPU / SoC | ARM64, 8 logical CPUs; SoC properties SM7150, sm6150 and machine SDMMAGPIE | Identifiers observed; exact silicon variant unresolved | Not implemented |
| RAM | MemTotal 5,779,244 kB (~5.51 GiB); marketed configuration 6 GB | Reported | Not implemented |
| GPU | Adreno 618; OpenGL ES 3.2; driver V@0502.0 | Confirmed by SurfaceFlinger | Not implemented |
| Display | Android physical resolution 1080 × 2460 | Resolution confirmed; panel/controller unknown | Not implemented |
| Touch | ILITEK_TDDI; 10 multitouch slots; coordinate range 0–1079 × 0–2459 | Controller label and input capabilities observed | Not implemented |
| Wi-Fi | wlan0 up; ICNSS platform path; vendor module file qca_cld3_wlan.ko; Android driver/firmware versions recorded | Android stack observations confirmed; exact WLAN chipset unknown | Not implemented |
| Battery | Li-ion; Android reports GOOD, 94%, 4,428 mV, 26.2 °C, 738 cycles | Battery telemetry observed | Not implemented |
| Audio | Speaker, built-in microphone and wired-headphone routes | Android routes observed; codec unknown; investigation deferred | Not implemented |
| Bluetooth | Project policy | Disabled by design | Not in scope |

## Key evidence

### CPU / SoC / memory

- `ro.soc.model=SM7150`
- `ro.board.platform=sm6150`
- `/sys/devices/soc0/machine=SDMMAGPIE`
- `ro.hardware=qcom`
- ABI list: `arm64-v8a,armeabi-v7a,armeabi`
- Eight logical processors reported in `/proc/cpuinfo`.
- `MemTotal=5,779,244 kB`; `MemAvailable=1,551,724 kB` at audit time.

The SoC model property and board-platform property are different strings. Preserve both; do not infer a more specific silicon revision from them alone.

### GPU

SurfaceFlinger reported:

```text
Qualcomm, Adreno (TM) 618
OpenGL ES 3.2
V@0502.0
Date: 01/22/22
```

Android's `ro.opengles.version=196610` also corresponds to the reported OpenGL ES 3.2 capability. This does not establish Metal compatibility.

### Display / touch

- `wm size`: physical size 1080 × 2460.
- Input device label: `ILITEK_TDDI`.
- ABS_X: 0–1079; ABS_Y: 0–2459.
- Multitouch slots: 0–9 (10 slots).
- The panel model, display controller and exact touch IC part number were not identified.

### Wi-Fi

- `wlan0` exists and was UP/LOWER_UP; `p2p0` was present but down.
- WLAN interface parent path: `18800000.qcom,icnss`.
- Platform driver symlink: `icnss`.
- Loaded module name observed in `/proc/modules`: `wlan`.
- Vendor module file observed: `qca_cld3_wlan.ko`.
- Android driver version: `5.2.022.9Z`.
- Firmware version: `3.2.2.0.947.6`; hardware version string `40090000`.
- Android reported 2.4 GHz and 5 GHz channel entries in the current country configuration.
- Exact WLAN chipset was not identified. The ICNSS parent and module filename are not sufficient to name the radio chip.

### Battery / power

Android battery service reported:

- Level 94%; status CHARGING; health GOOD; present true.
- Voltage 4,428 mV; temperature 262 tenths °C (26.2 °C).
- Li-ion; cycle count 738.
- Full-charge capacity 4,939,000 µAh; design capacity 6,174,000 µAh.
- USB powered true; AC and wireless powered false.

The reported full-charge capacity is about 80% of the reported design capacity. This is Android fuel-gauge telemetry, not a laboratory capacity test.

### Audio

Android audio policy exposed routes for speaker output, built-in microphone input and wired headphones. AudioFlinger showed PCM 16-bit HAL streams and PCM float processing on some outputs. The exact codec, amplifier and audio bus were not identified. Further audio investigation is temporarily deferred.

## Next engineering boundary

1. Preserve this Android baseline as evidence.
2. Identify exact board-level components and boot handoff before writing drivers.
3. Audit the selected XNU source and its supported ARM64 platform assumptions.
4. Treat each native driver as unimplemented until source, integration and physical-device tests exist.

No Android vendor kernel module or firmware blob should be assumed loadable by XNU.
