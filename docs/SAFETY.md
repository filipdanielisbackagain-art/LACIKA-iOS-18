# Device safety and recovery

This is experimental low-level operating-system research. Incorrect boot images or hardware assumptions can make a handset unbootable.

- Back up personal data before bootloader or firmware work.
- Confirm exact model XT2135-2 and record the full build fingerprint.
- Keep correct stock firmware and a tested Motorola recovery procedure available.
- Understand that bootloader unlocking may wipe data.
- Prefer read-only ADB inspection.
- Never run fastboot flash, erase, format, partitioning or unlock commands from project scripts.
- Do not assume fastboot boot is supported for a particular image/device.
- Stop if device identity, image format, boot chain or recovery path is uncertain.

The inspection utility only reads Android properties and writes a local report. Review it before sharing because it may contain identifying device details.
