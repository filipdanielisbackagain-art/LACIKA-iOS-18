# Driver development plan

The initial stock-Android hardware audit is recorded under `devices/motorola/hanoip/hardware/`. **No Moto G60 XNU driver is implemented in this repository.**

## Audit priorities

1. Display and touch: resolution 1080 × 2460 and ILITEK_TDDI input label observed; exact panel/controller parts still unknown.
2. Wi-Fi: Android WLAN interface, ICNSS parent, module filename and Android driver/firmware versions recorded; exact radio chipset remains unknown.
3. GPU: Adreno 618 and Android GLES 3.2 observed; native XNU driver and Metal support do not exist yet.
4. Power: Android battery telemetry recorded; exact fuel gauge and charger IC are unknown.
5. Audio: Android speaker/microphone/headphone routes observed; deeper investigation temporarily deferred.
6. Buttons, thermal sensors, storage and other platform devices: identify exact components and interfaces before implementation.

## Driver requirements

Identify exact component, bus, interrupt, power rail, firmware dependency, kernel interface and upstream source before coding. Record evidence from the exact device and firmware. Do not guess registers or reuse a driver solely because two devices use Qualcomm chips.

Each driver needs build integration, error handling, power sequencing, documentation and a physical-device test. Source presence or successful compilation is not proof of operation.

Android vendor kernel modules and firmware must not be assumed compatible with XNU.
