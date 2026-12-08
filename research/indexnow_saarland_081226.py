#!/usr/bin/env python3
"""IndexNow-Submit für Region Saarland (Region-URL + Homepage), 08.12.2026."""
import json, subprocess, sys

HOST = 'https://zuhausebleiben-kompass.de'
KEY_FILE = '/indexnow-key.txt'
key = subprocess.run(['curl', '-sS', HOST + KEY_FILE], capture_output=True, text=True).stdout.strip()
assert len(key) >= 20, f'key fetch failed: {key[:40]!r}'
print('key ok:', key[:6] + '...')

urls = [HOST + '/region/saarland.html', HOST + '/']
payload = json.dumps({
    'host': 'zuhausebleiben-kompass.de',
    'key': key,
    'keyLocation': HOST + KEY_FILE,
    'urlList': urls,
})
r = subprocess.run(['curl', '-sS', '-o', '/dev/null', '-w', '%{http_code}', '-X', 'POST',
                    '-H', 'Content-Type: application/json; charset=utf-8',
                    '--data-binary', payload, 'https://api.indexnow.org/indexnow'],
                   capture_output=True, text=True)
print('indexnow status:', r.stdout)
sys.exit(0 if r.stdout == '200' or r.stdout == '202' else 1)
