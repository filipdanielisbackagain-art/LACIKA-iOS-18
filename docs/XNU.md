# XNU source audit

Official source: https://github.com/apple-oss-distributions/xnu

Before integration, record exact repository URL and immutable commit SHA; release/tag and verified Darwin mapping; supported architectures and platform assumptions; compiler, SDK and build tools; license notices; HakiOS patch provenance; and differences from the intended Darwin 24 target.

Do not infer Darwin 24 compatibility from a project name or device registry claim. Do not mix kernel versions or copy private Apple platform code. Establish whether the selected public XNU source can be built and adapted for this non-Apple ARM64 platform.

XNU source alone does not provide the complete iOS userspace, proprietary drivers, platform firmware or Apple signing/boot chain.
