# Changelog

## Unreleased — Moto G60 hardware audit update
- Added a consolidated hardware audit report and machine-readable Android audit record.
- Added per-subsystem evidence notes for CPU/SoC, GPU, display/touch, Wi-Fi, battery/power and temporarily deferred audio.
- Recorded Android-side Adreno 618 / OpenGL ES 3.2 observations.
- Recorded Android WLAN interface, ICNSS path, module filename, driver version and firmware version; exact WLAN chipset remains unknown.
- Recorded display resolution and ILITEK_TDDI touch input observations.
- Recorded battery service telemetry and Android audio routes.
- Updated device manifest, compatibility matrix, driver plan, graphics notes, roadmap and README.
- No XNU kernel, native driver, bootloader or bootable artifact was added. Android observations are not claims of native Darwin support.

## Initial scaffold
- Added initial architecture and engineering documentation.
- Added Moto G60 target manifest and compatibility matrix.
- Added read-only ADB inspection and JSON manifest validation utilities.
- Added safety guidance and basic CI validation.
