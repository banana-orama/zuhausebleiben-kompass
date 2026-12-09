#!/usr/bin/env python3
"""CI-Wait für Commit dfb521f5cabc6e608ee674291ec4fdaf167663b4 (gh run list, SHA-Assertion)."""
import subprocess, sys, time

SHA = "dfb521f5cabc6e608ee674291ec4fdaf167663b4"
assert subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip() == SHA, 'SHA-Mismatch: Template stale?'

deadline = time.time() + 900
run_id = None
while time.time() < deadline:
    out = subprocess.run(['gh', 'run', 'list', '--commit', SHA, '--json', 'databaseId,status,conclusion,displayTitle', '--limit', '5'], capture_output=True, text=True)
    import json
    runs = json.loads(out.stdout) if out.stdout.strip() else []
    if runs:
        r = runs[0]
        print(f"poll: {r['status']} / {r.get('conclusion')} / id {r['databaseId']} / {r['displayTitle'][:60]}")
        if r['status'] == 'completed':
            if r.get('conclusion') == 'success':
                print(f"CI SUCCESS auf {SHA} (run {r['databaseId']})")
                sys.exit(0)
            print("CI FAILED:", r.get('conclusion'))
            sys.exit(1)
    time.sleep(20)
print("timeout ohne CI-Abschluss")
sys.exit(1)
