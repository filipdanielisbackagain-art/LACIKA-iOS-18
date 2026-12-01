# Darwin and iOS userspace feasibility

A booting XNU kernel is not a complete Darwin userspace, and Darwin userspace is not automatically a complete iOS 18 installation.

Research launchd, early userspace, Mach/BSD services, system libraries, platform frameworks, daemons, firmware dependencies, trust, code-signing and restore-image compatibility separately.

The complete iOS userspace contains proprietary Apple components. Do not commit IPSW files, proprietary frameworks, private keys, certificates or copyrighted binaries. Do not bypass activation, DRM or platform security. Any restore workflow must be lawful and must not promise compatibility until demonstrated.
