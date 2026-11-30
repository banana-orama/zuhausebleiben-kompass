#!/usr/bin/env python3
"""Live-Readback 30.11.2026: öffentliche URL prüfen (nicht nur dist/Build).
Erwartet wird der Deploy von Commit cf1c850 (GitHub Pages laggt CI um Minuten —
bei 404/Altstand warten und erneut pollen).
"""
import re
import subprocess
import sys
import time

BASE = 'https://zuhausebleiben-kompass.de'
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'


def fetch(path):
    r = subprocess.run(['curl', '-sS', '-L', '--compressed', '-A', UA, '--max-time', '30',
                        f'{BASE}{path}'], capture_output=True)
    return r.stdout.decode('utf-8', 'replace')


def count(text, needle):
    return text.count(needle)


def robots(text):
    m = re.search(r'name="robots" content="([^"]+)"', text)
    return m.group(1) if m else 'KEIN-ROBOTS'


def wait_for_deploy(max_rounds=20):
    """Deploy-Lag: bis der Money-Page-Stempel '30. November' live erscheint pollen."""
    for i in range(max_rounds):
        t = fetch('/treppenlift-zuschuss.html')
        if count(t, '30. November 2026') >= 3:
            print(f'Deploy-Live nach {i + 1} Poll(s).')
            return
        print(f'Poll {i + 1}: noch Altstand ({count(t, "23. November 2026")}× 23-Nov / {count(t, "30. November 2026")}× 30-Nov) — 30 s warten')
        time.sleep(30)
    print('WARN: Deploy-Stand nicht erreicht — Readback bricht ab.')
    sys.exit(2)


wait_for_deploy()
fails = []


def check(label, cond):
    print(('PASS  ' if cond else 'FAIL  ') + label)
    if not cond:
        fails.append(label)


# --- money-page ---
t = fetch('/treppenlift-zuschuss.html')
check('money-page HTTP+robots index,follow', robots(t) == 'index,follow')
check('money-page 30. November 2026 x3+ (Intro/Sektion/FAQ+JSON-LD)', count(t, '30. November 2026') >= 3)
check('money-page Status am 30.11.2026 x1', count(t, 'Status am 30.11.2026') == 1)
check('money-page 0x 23. November / Status am 23.11', count(t, '23. November 2026') == 0 and count(t, 'Status am 23.11') == 0)
check('money-page geprüft 2026-11-30 x6 (7 Quellen, §554 bleibt alt)', count(t, 'geprüft 2026-11-30') == 6)
check('money-page 0x geprüft 2026-11-23 (altstempel weg)', count(t, 'geprüft 2026-11-23') == 0)
check('money-page Ampel-Rows unverändert: 220.000 x1+, 10.000 x1+', count(t, '220.000') >= 1 and count(t, '10.000') >= 1)
check('money-page 455-B-Verbatim „Diesen Zuschuss können Sie nicht mehr beantragen" x1+', count(t, 'Diesen Zuschuss können Sie nicht mehr beantragen') >= 1)
check('money-page §40-Zahlen: 4.180/16.720', count(t, '4.180') >= 1 and count(t, '16.720') >= 1)

# --- 3 KfW-Ratgeber ---
# Renderer spiegelt FAQ-Answers ins JSON-LD → jedes Prosa-Datum kann 2× im HTML
# stehen. Verbindliche Signale: neues Datum mind. n×, altes Datum exakt 0×,
# geprüft-2026-11-30-Quellenfooter exakt 4×.
for path, n30 in [('/bad-umbau-barrierefrei.html', 2), ('/bodengleiche-dusche-altbau.html', 2), ('/wanne-zur-dusche.html', 1)]:
    t = fetch(path)
    check(f'{path}: robots index,follow', robots(t) == 'index,follow')
    check(f'{path}: 30. November 2026 >= {n30} (JSON-LD-Duplikate möglich)', count(t, '30. November 2026') >= n30)
    check(f'{path}: 0x 23. November', count(t, '23. November 2026') == 0)
    check(f'{path}: geprüft 2026-11-30 x4', count(t, 'geprüft 2026-11-30') == 4)

# --- DRV-Fix-Seite ---
t = fetch('/treppenlift-foerderung-ohne-pflegegrad.html')
check('ohne-pflegegrad: robots index,follow', robots(t) == 'index,follow')
check('ohne-pflegegrad: DRV www-URL im Quellenblock x1', count(t, 'https://www.deutsche-rentenversicherung.de/DRV/DE/Reha/Berufliche-Reha/berufliche-reha.html') == 1)
check('ohne-pflegegrad: 0x Nicht-www-DRV-URL', count(t, '"https://deutsche-rentenversicherung.de') == 0)
check('ohne-pflegegrad: DRV geprüft 2026-11-30 x1 (Restquellen bleiben 11-11)', count(t, 'geprüft 2026-11-30') == 1)
check('ohne-pflegegrad: geprüft 2026-11-11 x27 unverändert', count(t, 'geprüft 2026-11-11') == 27)

# --- Homepage ---
t = fetch('/index.html')
check('Homepage robots index,follow', robots(t) == 'index,follow')

print('=' * 70)
print(f'ERGEBNIS: {len(fails)} FAIL von 22 Checks' if fails else 'ERGEBNIS: alle 22 Checks PASS — Deploy live verifiziert.')
if fails:
    for f in fails:
        print('  FAIL:', f)
    sys.exit(1)
