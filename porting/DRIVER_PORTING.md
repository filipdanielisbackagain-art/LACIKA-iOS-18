# Driver porting rules

Before reusing a driver, compare SoC generation, register layout, bus topology, interrupts, DMA/IOMMU, power sequencing, clocks, resets, firmware ABI and kernel API. Document evidence and exact upstream commit.

Do not copy binary firmware or proprietary drivers without reviewing license and redistribution rights. Keep device-specific quirks in the device port rather than generic code.
