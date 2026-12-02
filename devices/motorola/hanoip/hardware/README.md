# hanoip hardware evidence

This folder contains the read-only Android 12 hardware audit for the Motorola Moto G60 (XT2135-2).

- `android-audit.json`: compact machine-readable observations.
- `cpu-soc.md`: processor and SoC identifiers.
- `gpu.md`: Adreno 618 and Android graphics stack.
- `display-touch.md`: display dimensions and touch input observations.
- `wifi.md`: Android WLAN stack evidence and unknowns.
- `power-battery.md`: Android battery service telemetry.
- `audio-deferred.md`: audio routes found; deeper investigation paused.

These are stock-Android observations only. They are not XNU drivers, firmware ports or proof of Darwin support. Do not put proprietary firmware blobs, private keys, or device-specific secrets in this directory.
