# Boot-chain investigation

Answer these questions before creating or testing an image:
1. What bootloader mode and unlock state does the exact XT2135-2 support?
2. Does it accept a temporary image through fastboot boot?
3. What image format, header, page size, load address and handoff contract are expected?
4. Does HakiOS require UEFI or another intermediate loader?
5. How are memory map, device tree, initrd and kernel arguments passed?
6. What serial/debug output is available?
7. What is the tested recovery route?

No image should be tested until the boot contract is documented from source and exact device evidence. ADB/Fastboot presence does not prove a particular boot image is accepted.
