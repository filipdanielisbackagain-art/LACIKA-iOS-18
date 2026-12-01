# Porting to another device

Generic platform work must be separate from device-specific configuration. Additional devices are research targets, not automatically supported products.

Every new port needs exact manufacturer/model/codename/variant; SoC, CPU, RAM and GPU; bootloader state and boot contract; firmware fingerprint; public device-tree and kernel sources and licenses; hardware component identification; compatibility matrix; and recovery/test plan.

Create a new directory under devices/<vendor>/<codename>/. Never modify the hanoip manifest to represent another device. Share code only after hardware interfaces and SoC compatibility are established.
