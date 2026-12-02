# CPU and SoC observations

## Android properties

- Architecture: AArch64 / ARM64.
- Logical processors reported: 8.
- ABI list: `arm64-v8a,armeabi-v7a,armeabi`.
- `ro.soc.model=SM7150`.
- `ro.board.platform=sm6150`.
- `/sys/devices/soc0/machine=SDMMAGPIE`.
- `ro.hardware=qcom`.
- `/proc/meminfo` MemTotal: 5,779,244 kB (~5.51 GiB).

## Important identifier note

The SoC model property (`SM7150`) and board platform property (`sm6150`) are distinct values from different Android properties. Preserve both exactly as reported. The audit has not independently verified a more specific silicon suffix or stepping. Do not silently normalize these strings or infer a precise SoC variant from them.

The handset is marketed/configured as a 6 GB Moto G60 variant; the kernel-reported MemTotal is lower because Android and firmware reserve memory.

## XNU status

CPU topology and Android properties are inventory evidence only. XNU platform support, exception-level handoff, memory map, interrupt controller, timers, SMP bring-up and device-tree/ACPI handoff remain unimplemented and unverified.
