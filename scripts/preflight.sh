#!/usr/bin/env bash
set -euo pipefail
missing=0
for tool in git python3 adb fastboot; do
  if command -v "$tool" >/dev/null 2>&1; then
    printf 'OK   %s: %s\n' "$tool" "$(command -v "$tool")"
  else
    printf 'MISS %s\n' "$tool"
    missing=1
  fi
done
if command -v python3 >/dev/null 2>&1; then
  python3 --version
  python3 scripts/validate_config.py
fi
if [[ "$missing" -ne 0 ]]; then
  echo 'Install missing tools before device inspection.'
  exit 1
fi
echo 'Preflight complete. No device changes were made.'
