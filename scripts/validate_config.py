#!/usr/bin/env python3
"""Validate device manifests without third-party dependencies."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = sorted((ROOT / 'devices').glob('*/*/device.json'))
REQUIRED = {'schema_version','vendor','marketing_name','model','codename','soc','gpu','target_ram_gib','android_baseline','reported_firmware_target','os_research_target','boot_method_preference','bluetooth_policy','status','notes'}

def main() -> int:
    if not MANIFESTS:
        print('ERROR: no device manifests found', file=sys.stderr)
        return 1
    failed = False
    for path in MANIFESTS:
        try:
            data = json.loads(path.read_text(encoding='utf-8'))
            missing = REQUIRED - data.keys()
            if missing:
                raise ValueError('missing fields: ' + ', '.join(sorted(missing)))
            if data['schema_version'] != 1:
                raise ValueError('unsupported schema_version')
            if data['bluetooth_policy'] != 'disabled_by_design':
                raise ValueError('Bluetooth must remain disabled_by_design')
            if not isinstance(data['target_ram_gib'], (int, float)):
                raise ValueError('target_ram_gib must be numeric')
            if not isinstance(data['notes'], list):
                raise ValueError('notes must be a list')
            print('OK:', path.relative_to(ROOT))
        except (OSError, json.JSONDecodeError, ValueError, TypeError) as exc:
            failed = True
            print('ERROR:', path.relative_to(ROOT), exc, file=sys.stderr)
    return 1 if failed else 0

if __name__ == '__main__':
    raise SystemExit(main())
