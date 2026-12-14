#!/usr/bin/env python3
"""CI-Wait 14.12.2026: wartet auf den GitHub-Actions-Run des aktuellen HEAD-Shas.

Nimmt den SHA zur Laufzeit via git rev-parse (Lesson: abgeleitete CI-Wait-Skripte
können stale/ fremd-editierte SHA-Literale erben — nach dem Ableiten immer gegen
git rev-parse HEAD des Commits under test prüfen). Pollt gh run list bis der Run
des SHAs abgeschlossen ist. Exit 0 nur bei conclusion=success.
"""
import json
import subprocess
import sys
import time

sha = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True,
                     cwd='/Users/mac/agentic-business/barrierefrei-leads').stdout.strip()
print(f'Warte auf CI für HEAD {sha}')

deadline = time.time() + 1500  # 25 min
run = None
while time.time() < deadline:
    r = subprocess.run(
        ['gh', 'run', 'list', '--commit', sha, '--limit', '5', '--json',
         'databaseId,status,conclusion,workflowName,headSha'],
        capture_output=True, text=True,
        cwd='/Users/mac/agentic-business/barrierefrei-leads')
    if r.returncode == 0 and r.stdout.strip():
        try:
            runs = json.loads(r.stdout)
        except json.JSONDecodeError:
            runs = []
        if runs:
            run = runs[0]
            if run.get('status') == 'COMPLETED':
                break
    print(f'[{time.strftime("%H:%M:%S")}] noch kein abgeschlossener Run für {sha[:8]} …')
    time.sleep(20)

if not run:
    print('FEHLER: kein CI-Run gefunden (Timeout)')
    sys.exit(1)
print(f"Run {run['databaseId']} ({run.get('workflowName')}): status={run['status']} conclusion={run.get('conclusion')}")
if run.get('conclusion') != 'success':
    sys.exit(1)
print('CI success für', sha[:8])
