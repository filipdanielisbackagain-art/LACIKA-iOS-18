# Adding a new device

1. Create a new vendor/codename directory; do not overwrite hanoip.
2. Replace every device-specific field with verified data.
3. Record source URLs, immutable revisions and license notes.
4. Document boot chain and recovery method.
5. Identify exact chips and firmware dependencies.
6. Create a per-device compatibility matrix.
7. Add manifest validation.
8. Keep unverified features marked Not tested.
9. Do not boot or flash before safety review.

A matching CPU architecture alone does not make a device supported.
