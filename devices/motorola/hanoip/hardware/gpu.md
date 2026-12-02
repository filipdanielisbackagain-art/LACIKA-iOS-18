# GPU investigation

## Android-side findings

- GPU: Qualcomm Adreno 618.
- SurfaceFlinger reported OpenGL ES 3.2.
- Android GPU driver string: `V@0502.0`.
- Driver date shown by SurfaceFlinger: 2022-01-22.
- `ro.opengles.version=196610`.

## XNU status

**Native Adreno 618 driver: not implemented and not tested. Metal: not implemented.**

The Android OpenGL ES capability and Qualcomm Android driver do not establish that a Darwin driver exists. Metal is a separate API and driver stack; OpenGL ES 3.2 is not evidence of Metal support.

Before implementation, identify the exact GPU firmware interface, memory management, command submission, interrupts, power domains, display integration and relevant upstream documentation. Any graphics claim requires physical-device rendering tests.
