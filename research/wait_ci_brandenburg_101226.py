#!/usr/bin/env python3
"""CI-Wait für Commit 4631dcc5574e1bfae183401189e312c64cd2cebb (gh run list, SHA-Assertion)."""
import subprocess, sys, time, json

SHA = "4631dcc5574e1bfae183401189e312c64cd2cebb"
assert subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip() == SHA, 'SHA-Mismatch: Template stale?'
deadline = time.time() + 900
while time.time() < deadline:
    out = subprocess.run(['gh', 'run', 'list', '--commit', SHA, '--json', 'databaseId,status,conclusion,displayTitle', '--limit', '5'],
                         capture_output=True, text=True)
    if out.returncode == 0:
        runs = json.loads(out.stdout or '[]')
        if runs:
            for r in runs:
                print(r.get('status'), r.get('conclusion'), r.get('databaseId'))
            if all(r.get('status') == 'COMPLETED' for r in runs):
                ok = all(r.get('conclusion') == 'SUCCESS' for r in runs)
                print('FINAL:', 'SUCCESS' if ok else 'NOT-GREEN')
                sys.exit(0 if ok else 2)
    else:
        print('gh error:', out.stderr[:120])
    time.sleep(30)
print('TIMEOUT')
sys.exit(3)
