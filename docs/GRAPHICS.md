# Graphics and Metal research

## Android-side audit

The Moto G60 reports a Qualcomm Adreno 618 GPU. SurfaceFlinger reports OpenGL ES 3.2 with Android driver string `V@0502.0` (date shown: 2022-01-22). Android also reports `ro.opengles.version=196610`.

This confirms the Android graphics stack's reported GPU identity and API capability. It does not establish that the same driver can run under XNU.

## Required separation

Keep display scanout, GPU firmware/bring-up, rendering APIs, API translation layers and Apple's Metal API distinct.

A working framebuffer or GPU does not imply Metal support. OpenGL ES 3.2 is not evidence of Metal compatibility.

## Native status

- Adreno 618 XNU driver: not implemented.
- GPU firmware integration under XNU: not implemented.
- Metal API implementation: not implemented.
- Physical-device rendering tests: not performed.

Before implementation, identify the exact GPU firmware interface, memory management, command submission, interrupts, power domains and display integration. Do not advertise native Metal support without a genuine implementation, defined API coverage and physical-device workload tests.
