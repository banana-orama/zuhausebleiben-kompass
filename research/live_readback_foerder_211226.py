#!/usr/bin/env python3
"""Live-Readback (21.12.2026): Bestätigt, dass die 14.12-Bumps des Förderlaufs
jetzt LIVE sind (Betreiber-Push seit 14.12 erfolgte; b6fd639 ist in origin/main).
Zeigt den Pre-Push-Stand der heutigen 21.12-Änderungen (noch nicht live — erwartet).
"""
import re
import subprocess
import sys

UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
BASE = 'https://zuhausebleiben-kompass.de'

PAGES = [
    ('treppenlift-zuschuss.html', [
        ('Status am 14.12.2026', 1),
        ('14. Dezember 2026', 3),
        ('9. November 2026', 0),
        ('geprüft 2026-12-14', 1),
    ]),
    ('badumbau-kosten.html', [
        ('geprüft am 14.12.2026', 2),
        ('geprüft am 21.12.2026', 0),
    ]),
    ('treppenlift-mieten-oder-kaufen.html', [
        ('geprüft am 14.12.2026', 2),
    ]),
    ('wohnumfeldverbesserung-beantragen.html', [
        ('14. Dezember 2026', 1),
    ]),
]

fails = 0
for page, needles in PAGES:
    r = subprocess.run(['curl', '-sS', '-L', '-A', UA, '--compressed', '--max-time', '40',
                        f'{BASE}/{page}'], capture_output=True)
    html = r.stdout.decode('utf-8', 'replace')
    robots = re.search(r'<meta name="robots" content="([^"]+)"', html)
    code = subprocess.run(['curl', '-sS', '-o', '/dev/null', '-w', '%{http_code}', '-A', UA,
                           '--max-time', '30', f'{BASE}/{page}'], capture_output=True, text=True).stdout.strip()
    print(f'--- {page}: HTTP {code}, robots={robots.group(1) if robots else "FEHLT"}')
    if code != '200' or not robots or robots.group(1) != 'index,follow':
        fails += 1
        print('     FAIL: Status/robots')
    for needle, expect in needles:
        n = html.count(needle)
        ok = n >= expect if expect > 0 else n == 0
        mark = 'PASS' if ok else 'FAIL'
        if not ok:
            fails += 1
        print(f'  {mark}  "{needle}": {n} (erwartet {">=" + str(expect) if expect > 0 else "0"})')

# Homepage
r = subprocess.run(['curl', '-sS', '-o', '/dev/null', '-w', '%{http_code}', '-A', UA,
                    '--max-time', '30', f'{BASE}/'], capture_output=True, text=True)
home = r.stdout.strip()
robots = subprocess.run(['curl', '-sS', '-L', '-A', UA, '--compressed', '--max-time', '30',
                         f'{BASE}/'], capture_output=True).stdout.decode('utf-8', 'replace')
m = re.search(r'<meta name="robots" content="([^"]+)"', robots)
print(f'--- Homepage: HTTP {home}, robots={m.group(1) if m else "FEHLT"}')
if home != '200' or not m or m.group(1) != 'index,follow':
    fails += 1

print()
if fails:
    print(f'ERGEBNIS: {fails} FAIL(s)')
    sys.exit(1)
print('ERGEBNIS: alle Readback-Assertionen PASS — 14.12-Förderdaten sind live.')
