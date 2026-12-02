# Display and touch investigation

## Android-side findings

- Android physical display size: 1080 × 2460.
- Touch device label: `ILITEK_TDDI`.
- Absolute X range: 0–1079.
- Absolute Y range: 0–2459.
- Multitouch slots: 0–9 (10 slots).
- Input device reports direct-touch behavior.

## Unknowns

The exact LCD/OLED panel model, display controller, bridge/interface, refresh modes, panel initialization sequence and exact touch IC part number have not been identified. The Android touch label is not sufficient to establish the exact controller revision.

## XNU status

Display scanout and native touch support are **not implemented and not tested**. Resolution and input events observed under Android do not prove that XNU can initialize the panel or touchscreen.
