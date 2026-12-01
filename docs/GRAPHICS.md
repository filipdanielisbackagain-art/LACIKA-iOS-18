# Graphics and Metal research

Target GPU: Qualcomm Adreno 618. Identify the exact display controller, panel, GPU firmware and memory/command interfaces before implementation.

Keep display scanout, GPU firmware/bring-up, rendering APIs, API translation layers and Apple's Metal API distinct.

A working framebuffer or GPU does not imply Metal support. This repository currently has no Adreno driver or Metal implementation. Do not advertise native Metal support without a genuine implementation, defined API coverage and physical-device workload tests.
