#!/usr/bin/env python3
"""CI-Status des Docs-Commits pruefen (echte HEAD-SHA gegen die Actions-API)."""
import json
import subprocess
import urllib.request

SHA = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()
print('HEAD =', SHA)
url = f'https://api.github.com/repos/banana-orama/zuhausebleiben-kompass/actions/runs?head_sha={SHA}'
with urllib.request.urlopen(url, timeout=60) as r:
    d = json.loads(r.read().decode())
for run in d.get('workflow_runs', [])[:3]:
    print(run['id'], run['status'], run['conclusion'], run['head_sha'][:8])
runs = d.get('workflow_runs', [])
ok = bool(runs) and runs[0]['status'] == 'completed' and runs[0]['conclusion'] == 'success'
print('DOCS-CI:', 'SUCCESS' if ok else ('PENDING/FAIL' if runs else 'NO RUNS YET'))
