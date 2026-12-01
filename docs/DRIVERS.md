# Driver development plan

No Moto G60 driver is implemented in this scaffold.

Identify exact component, bus, interrupt, power rail, firmware dependency, kernel interface and upstream source before coding. Record evidence from the exact device and firmware. Do not guess registers or reuse a driver solely because two devices use Qualcomm chips.

Research tracks: display/panel; touch/multitouch; power/thermal; power and volume buttons; battery fuel gauge; charger/USB power; Wi-Fi chipset/firmware; audio codec/amplifier/routing; Adreno 618 GPU.

Each driver needs build integration, error handling, power sequencing, documentation and a physical-device test. Source presence or successful compilation is not proof of operation.
