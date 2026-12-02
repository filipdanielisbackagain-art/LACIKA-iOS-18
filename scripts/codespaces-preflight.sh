#!/usr/bin/env bash
# Read-only environment preflight for the first LACIKA-iOS-18 Codespace.
# This script does not install packages, download source, or build/flash images.
set -u

echo "=== LACIKA-iOS-18 Codespaces preflight ==="
echo
echo "--- Host ---"
uname -a
if [ -r /etc/os-release ]; then
  . /etc/os-release
  printf 'OS: %s (%s)\n' "${PRETTY_NAME:-unknown}" "${VERSION_ID:-unknown}"
fi
printf 'CPU cores visible: '
nproc 2>/dev/null || echo "unknown"

echo
echo "--- Memory ---"
if command -v free >/dev/null 2>&1; then
  free -h
elif [ -r /proc/meminfo ]; then
  grep -E 'MemTotal|MemAvailable|SwapTotal' /proc/meminfo
else
  echo "Memory information unavailable"
fi

echo
echo "--- Disk ---"
df -h .

echo
echo "--- Tool availability ---"
for tool in git python3 make clang clang-19 clang-20 ld.lld ld64.lld llvm-nm llvm-ar gawk file sha256sum qemu-system-aarch64; do
  if command -v "$tool" >/dev/null 2>&1; then
    printf '%-22s %s\n' "$tool" "$(command -v "$tool")"
  else
    printf '%-22s %s\n' "$tool" "not installed"
  fi
done

echo
echo "--- Versions ---"
git --version 2>/dev/null || true
python3 --version 2>/dev/null || true
clang --version 2>/dev/null | head -n 1 || true
make --version 2>/dev/null | head -n 1 || true

echo
echo "Preflight complete. No source was fetched and no image was built."
echo "Next: review the report, confirm machine resources, then pin the XNU toolchain."
