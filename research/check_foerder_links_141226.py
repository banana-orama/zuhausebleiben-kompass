#!/usr/bin/env python3
"""Link-Status aller im Live-Content zitierten offiziellen URLs (14.12.2026).

Sammelt: (a) alle sources[].url aus content-ready/*.json, (b) alle URLs bekannter
offizieller Domains aus dem Roh-JSON. Neu gegenüber 30.11.: deutsche-rentenversicherung
in der Offiziell-Liste (seit 30.11 zitiert, www-Form); Prüffläche wächst automatisch
mit den 5 neuen Artikeln 42–46.
Ein Retry bei 000/4xx/5xx (gesetze-im-internet Rate-Limit ist transient).
"""
import glob
import json
import re
import subprocess
import sys
import time
import urllib.parse

ROOT = '/Users/mac/agentic-business/barrierefrei-leads'
OFFICIAL = ('gesetze-im-internet', 'bundesgesundheitsministerium', 'kfw.de',
            'gkv-spitzenverband', 'nrwbank.de', 'stmb.bayern.de',
            'deutsche-rentenversicherung')

urls = set()
for f in glob.glob(f'{ROOT}/content-ready/*.json'):
    raw = open(f, encoding='utf-8').read()
    for m in re.findall(r'https://[^"\\\s]*(?:' + '|'.join(re.escape(d) for d in OFFICIAL) + r')[^"\\\s]*', raw):
        urls.add(m.rstrip('",').rstrip(','))
    try:
        art = json.loads(raw)
        for s in art.get('sources', []):
            u = s.get('url', '')
            if u.startswith('http'):
                urls.add(u.rstrip(','))
    except Exception as e:
        print(f'WARN  {f}: {e}')

print(f'Scope: {len(urls)} distinct URLs (46 Artikel)')
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
fails = []
ok = 0
for u in sorted(urls):
    p = urllib.parse.urlsplit(u)
    enc = urllib.parse.urlunsplit((p.scheme, p.netloc, urllib.parse.quote(p.path, safe="/@()%,;~$!&+=:'"), p.query, p.fragment))
    code = ''
    for attempt in (1, 2):
        r = subprocess.run(['curl', '-sS', '-A', UA, '-o', '/dev/null', '-w', '%{http_code}',
                            '--max-time', '25', '-L', enc], capture_output=True, text=True)
        code = r.stdout.strip()
        if code == '200':
            break
        time.sleep(2)
    mark = 'OK ' if code == '200' else 'FAIL'
    if code == '200':
        ok += 1
    else:
        fails.append((u, code))
    print(f'{mark} {code:>3}  {u}')

print()
print(f'ERGEBNIS: {ok}/{len(urls)} HTTP 200, {len(fails)} Fails:')
for u, code in fails:
    print(f'  {code}  {u}')
sys.exit(0)
