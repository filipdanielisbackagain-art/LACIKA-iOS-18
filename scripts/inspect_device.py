#!/usr/bin/env python3
"""Read-only ADB inspection. Never unlocks, flashes, erases or reboots."""
from datetime import datetime, timezone
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'build' / 'device-report.txt'
PROPERTIES = ['ro.product.manufacturer','ro.product.model','ro.product.device','ro.product.name','ro.build.fingerprint','ro.build.version.release','ro.build.version.sdk','ro.boot.hardware','ro.soc.model','ro.bootloader']

def run(args):
    return subprocess.run(args, text=True, capture_output=True, check=False)

def main() -> int:
    adb = shutil.which('adb')
    if not adb:
        print('ERROR: adb not found; install Android SDK Platform Tools.', file=sys.stderr)
        return 2
    result = run([adb, 'devices'])
    if result.returncode:
        print(result.stderr or 'adb devices failed', file=sys.stderr)
        return 2
    devices = [line.split()[0] for line in result.stdout.splitlines()[1:] if len(line.split()) >= 2 and line.split()[1] == 'device']
    if len(devices) != 1:
        print('Connect exactly one authorized Android device. Current adb devices output:')
        print(result.stdout)
        return 2
    serial = devices[0]
    lines = ['# LACIKA-iOS-18 read-only inspection', 'Captured UTC: ' + datetime.now(timezone.utc).isoformat(), 'Review and redact identifying information before sharing.', '', '[ADB properties]']
    for prop in PROPERTIES:
        item = run([adb, '-s', serial, 'shell', 'getprop', prop])
        value = item.stdout.strip() if item.returncode == 0 else '<error: ' + item.stderr.strip() + '>'
        lines.append(prop + '=' + value)
    mem = run([adb, '-s', serial, 'shell', 'cat', '/proc/meminfo'])
    lines.extend(['', '[Memory information]', mem.stdout.strip() or mem.stderr.strip()])
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print('Read-only report written to:', OUTPUT.relative_to(ROOT))
    print('Review and redact identifying information before publishing.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
