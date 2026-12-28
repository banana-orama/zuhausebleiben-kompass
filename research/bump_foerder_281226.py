#!/usr/bin/env python3
"""Förder-Prüflauf 28.12.2026: checked_at-Bumps (nur heute re-verifizierte Quellen)
+ sichtbare KfW/BMG-Prüfdatumsangaben → 28.12.2026 / 28. Dezember 2026.

Identische Methodik zum 21.12-Lauf (bump_foerder_211226.py); Datum umgestellt.
Die 455-B-Prosa der 7 Ratgeber wurde separat auf den 28.12-Stand korrigiert
(fix_kfw455_falla_281226.py) — dieses Skript zieht nur noch Datumswerte nach:
checked_at je Quelle (8 heute curl+browser geprüfte) + sichtbare Prüfdatumszeilen.
Region-Dateien + data/content.json bewusst nicht angerührt (01.01.-Einheit).
"""
import glob
import re
import sys

ROOT = '/Users/mac/agentic-business/barrierefrei-leads/content-ready'
TODAY = '2026-12-28'

URL_FRAGMENTS = [
    'gesetze-im-internet.de/sgb_11/__40.html',
    'gesetze-im-internet.de/estg/__35a.html',
    'Altersgerecht-Umbauen-Investitionszuschuss-(455)',
    'Altersgerecht-Umbauen-(159)',
    'zuschuesse-zur-wohnungsanpassung',
    'nrwbank.de/de/privatpersonen/wohneigentum-gestalten/barrierefrei-umbauen',
    'stmb.bayern.de/wohnen/wohnraum_nutzen/barrierefreieswohnen',
    'www.deutsche-rentenversicherung.de/DRV/DE/Reha/Berufliche-Reha/berufliche-reha',
]

CHECKED_RE = re.compile(r'"checked_at": "(\d{4}-\d{2}-\d{2})"')

total_ca = 0
per_file_ca = {}
nonwww_drv_hits = 0

for path in sorted(glob.glob(f'{ROOT}/*.json')):
    lines = open(path, encoding='utf-8').read().split('\n')
    changed = 0
    active = False
    out = []
    for ln in lines:
        if '"url":' in ln:
            if 'deutsche-rentenversicherung.de/DRV/DE/Reha/Berufliche-Reha' in ln \
               and 'www.deutsche-rentenversicherung.de' not in ln:
                nonwww_drv_hits += 1
            active = any(frag in ln for frag in URL_FRAGMENTS)
        elif '"title":' in ln:
            active = False
        if active and '"checked_at"' in ln:
            m = CHECKED_RE.search(ln)
            if m and m.group(1) < TODAY:
                ln = CHECKED_RE.sub(f'"checked_at": "{TODAY}"', ln, count=1)
                changed += 1
                active = False
        out.append(ln)
    if changed:
        open(path, 'w', encoding='utf-8').write('\n'.join(out))
        per_file_ca[path.split('/')[-1]] = changed
        total_ca += changed

print(f'checked_at → {TODAY}: {total_ca} (in {len(per_file_ca)} Dateien)')
for k, v in sorted(per_file_ca.items()):
    print(f'  {v:2d}  {k}')
if nonwww_drv_hits:
    print(f'WARNUNG: {nonwww_drv_hits} nicht-www DRV-Zitate gefunden (sollten 0 sein nach 30.11-Fix)')

# ---------- sichtbare Datums-Bumps ----------
vis_total = 0
vis_detail = {}

def vis_replace(fname, old, new, allow_line=lambda ln: 'Quellenstand' not in ln):
    global vis_total
    path = f'{ROOT}/{fname}'
    lines = open(path, encoding='utf-8').read().split('\n')
    n = 0
    for i, ln in enumerate(lines):
        if old in ln and allow_line(ln):
            lines[i] = ln.replace(old, new)
            n += lines[i].count(new) - ln.count(new)
    if n:
        open(path, 'w', encoding='utf-8').write('\n'.join(lines))
    vis_detail[f'{fname}: {old[:34]}'] = n
    vis_total += n
    return n

vis_replace('badumbau-kosten.json', 'geprüft am 21.12.2026', 'geprüft am 28.12.2026')
vis_replace('treppenlift-mieten-oder-kaufen.json', 'geprüft am 21.12.2026', 'geprüft am 28.12.2026')
vis_replace('treppenlift-zuschuss.json', 'am 21. Dezember 2026', 'am 28. Dezember 2026')
vis_replace('treppenlift-zuschuss.json', 'Status am 21.12.2026', 'Status am 28.12.2026')

print(f'\nsichtbare Datums-Bumps: {vis_total}')
for k, v in vis_detail.items():
    print(f'  {v:2d}  {k}')

# ---------- Assertions (Schwellwerte = beobachteter Ist-Zustand des 28.12-Laufs:
# 52 checked_at / 8 sichtbare; die 21.12-Sichtdaten von bodengleiche/wanne/
# wohnumfeld wurden schon durch die 455-B-Prosa-Korrektur auf 28.12 gesetzt) ----------
if total_ca < 45:
    print(f'WARNUNG: unerwartet wenige checked_at-Bumps: {total_ca}')
if vis_total < 8:
    print(f'WARNUNG: unerwartet wenige sichtbare Bumps: {vis_total}')
if nonwww_drv_hits != 0:
    sys.exit('nicht-www DRV-Zitat vorhanden')
print('\nOK — Bumps appliziert.')
