#!/usr/bin/env python3
"""Prüflauf 30.11.2026 — Content-Fixes + Prüfdaten-Bump.

1) URL-Normalisierung Deutsche Rentenversicherung (treppenlift-foerderung-ohne-pflegegrad):
   Zitierte Nicht-www-Form scheitert an TLS-Handshake von unserem Egress (curl 000,
   wiederholt); www-Form antwortet 200 direkt (kein Redirect, canonical = www-Form
   ohne Trailing Slash). Alle 4 [20]-Verbatim-Zitate heute auf der www-Form PASS
   (research/verify_drv_301126.py) — kosmetischer Zitier-Fix wie KfW-Kanonikalisierung
   am 02.11., kein Inhaltsfehler.
2) checked_at-Bump NUR für heute real neu verifizierte Quellen (§40 SGB XI, §35a EStG,
   KfW 455-B, KfW 159, BMG Wohnungsanpassung, NRW.BANK, StMB, DRV berufliche-reha)
   → 2026-11-30.
3) Sichtbare KfW-Abrufdaten 23. November → 30. November 2026 (durch heutigen
   curl-Volltext 49/49 + Browser-Check 11/11 belegt): bad-umbau ×2, bodengleiche ×2,
   wanne ×1, money-page ×3 + Ampel-Header „Status am 30.11.2026" ×1.

Zeilen-/String-Replace ohne JSON-Roundtrip. Exit 1 bei falschen Trefferzählern.
"""
import glob
import re
import subprocess
import sys

ROOT = '/Users/mac/agentic-business/barrierefrei-leads'
TODAY_ISO = '2026-11-30'

# ---------- 1) DRV-URL-Normalisierung ----------
F = f'{ROOT}/content-ready/treppenlift-foerderung-ohne-pflegegrad.json'
raw = open(F, encoding='utf-8').read()

OLD_URL = '"url": "https://deutsche-rentenversicherung.de/DRV/DE/Reha/Berufliche-Reha/berufliche-reha.html"'
NEW_URL = '"url": "https://www.deutsche-rentenversicherung.de/DRV/DE/Reha/Berufliche-Reha/berufliche-reha.html"'
n = raw.count(OLD_URL)
if n != 1:
    print(f'ABBRUCH: DRV-URL Treffer {n} != 1')
    sys.exit(1)
raw = raw.replace(OLD_URL, NEW_URL)

# checked_at der DRV-Quelle (Zeilen-Zustandsmaschine: erste checked_at-Zeile nach der URL-Zeile)
lines = raw.splitlines(keepends=True)
hit = 0
cur_drv = False
for i, line in enumerate(lines):
    if NEW_URL in line:
        cur_drv = True
        continue
    if cur_drv and '"checked_at"' in line:
        new = re.sub(r'"checked_at":\s*"2026-\d\d-\d\d"', f'"checked_at": "{TODAY_ISO}"', line)
        if new == line:
            print('ABBRUCH: checked_at-Zeile nach DRV-URL trug kein 2026-Datum')
            sys.exit(1)
        lines[i] = new
        hit += 1
        cur_drv = False
if hit != 1:
    print(f'ABBRUCH: DRV checked_at-Ersatz {hit} != 1')
    sys.exit(1)
raw = ''.join(lines)
open(F, 'w', encoding='utf-8').write(raw)
print(f'DRV-Fix: URL → www-Form + checked_at → {TODAY_ISO} OK')
subprocess.run(['python3', '-m', 'json.tool', F], capture_output=True, check=True)

# ---------- 2) checked_at-Bump (URL-Scope = heute verifiziert) ----------
SCOPE = (
    'gesetze-im-internet.de/sgb_11/__40.html',
    'Altersgerecht-Umbauen-Investitionszuschuss-(455)',
    'Altersgerecht-Umbauen-(159)',
    'bundesgesundheitsministerium.de/pflege-zu-hause/zuschuesse-zur-wohnungsanpassung',
    'nrwbank.de/de/privatpersonen/wohneigentum-gestalten/barrierefrei-umbauen',
    'stmb.bayern.de/wohnen/wohnraum_nutzen/barrierefreieswohnen/',
    'gesetze-im-internet.de/estg/__35a.html',
    'deutsche-rentenversicherung.de/DRV/DE/Reha/Berufliche-Reha',
)
total_ca = 0
for f in sorted(glob.glob(f'{ROOT}/content-ready/*.json')):
    lines = open(f, encoding='utf-8').read().splitlines(keepends=True)
    cur_url = ''
    n_ca = 0
    for i, line in enumerate(lines):
        m = re.search(r'"url":\s*"(https://www\.[^"]+|https://[^"]+)"', line)
        if m:
            cur_url = m.group(1)
            continue
        if '"checked_at"' in line and cur_url and any(s in cur_url for s in SCOPE):
            new = re.sub(r'"checked_at":\s*"2026-\d\d-\d\d"', f'"checked_at": "{TODAY_ISO}"', line)
            if new != line:
                lines[i] = new
                n_ca += 1
    if n_ca:
        open(f, 'w', encoding='utf-8').write(''.join(lines))
        total_ca += n_ca
        print(f'checked_at {f.split("/")[-1]}: {n_ca}')
print(f'checked_at gesamt: {total_ca}')

# ---------- 3) sichtbare Abrufdaten ----------
VISIBLE = {
    'bad-umbau-barrierefrei.json': [('23. November 2026', '30. November 2026', 2)],
    'bodengleiche-dusche-altbau.json': [('23. November 2026', '30. November 2026', 2)],
    'wanne-zur-dusche.json': [('23. November 2026', '30. November 2026', 1)],
    'treppenlift-zuschuss.json': [
        ('23. November 2026', '30. November 2026', 3),
        ('Status am 23.11.2026', 'Status am 30.11.2026', 1),
    ],
}
for fname, rules in VISIBLE.items():
    f = f'{ROOT}/content-ready/{fname}'
    raw = open(f, encoding='utf-8').read()
    for old, new, expect in rules:
        n = raw.count(old)
        if n != expect:
            print(f'ABBRUCH: {fname} Treffer {n} != {expect} für {old}')
            sys.exit(1)
        raw = raw.replace(old, new)
        print(f'sichtbar {fname}: {old} x{n} → {new}')
    open(f, 'w', encoding='utf-8').write(raw)
    subprocess.run(['python3', '-m', 'json.tool', f], capture_output=True, check=True)

# ---------- Sanity: keine 23-November-Reste im Scope ----------
rest = 0
for fname in VISIBLE:
    rest += open(f'{ROOT}/content-ready/{fname}', encoding='utf-8').read().count('23. November 2026')
    rest += open(f'{ROOT}/content-ready/{fname}', encoding='utf-8').read().count('Status am 23.11.2026')
if rest:
    print(f'ABBRUCH: {rest} Rest-Treffer im sichtbaren Scope')
    sys.exit(1)

print('FIX+BUMP abgeschlossen.')
