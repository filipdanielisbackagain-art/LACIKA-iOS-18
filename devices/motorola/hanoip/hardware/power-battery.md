# Battery and power observations

## Android battery service

| Field | Reported value |
|---|---:|
| Status | CHARGING |
| Health | GOOD |
| Present | true |
| Level | 94% |
| Voltage | 4,428 mV |
| Temperature | 262 tenths °C = 26.2 °C |
| Technology | Li-ion |
| Cycle count | 738 |
| Charge counter | 4,494,490 µAh |
| Full-charge capacity | 4,939,000 µAh |
| Design capacity | 6,174,000 µAh |
| USB powered | true |
| AC powered | false |
| Wireless powered | false |

Android reports full-charge capacity at approximately 80% of its reported design capacity. This is a fuel-gauge estimate, not a calibrated laboratory test.

## XNU status

Native battery telemetry, charging control and power management are **not implemented and not tested**. Android's health HAL output does not provide a ready-made XNU driver. Identify the fuel gauge, charger IC, buses, interrupts, thermal sensors and power sequencing before implementation.
