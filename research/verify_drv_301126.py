#!/usr/bin/env python3
"""DRV-Inhalts-Verifikation (30.11.2026): die 3 [20]-Verbatim-Zitate des Artikels
treppenlift-foerderung-ohne-pflegegrad gegen die LIVE-Seite (www-Form) prüfen.

Grund: zitierte Nicht-www-Form scheitert an TLS von unserem Egress; www-Form antwortet
200 direkt (kein Redirect). Normalisierung erst nach inhaltlicher Bestätigung.
"""
import html as htmllib
import re
import subprocess
import sys

UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
URL = 'https://www.deutsche-rentenversicherung.de/DRV/DE/Reha/Berufliche-Reha/berufliche-reha.html'
EV = '/Users/mac/agentic-business/barrierefrei-leads/research/evidence/foerder-301126-drv-berufliche-reha.html'

r = subprocess.run(['curl', '-sS', '-L', '--compressed', '-A', UA, '--max-time', '40', '-o', EV,
                    '-w', '%{http_code}', URL], capture_output=True, text=True)
code = r.stdout.strip()
print(f'HTTP {code}  {URL}')

raw = open(EV, 'rb').read().decode('utf-8', errors='replace')
txt = htmllib.unescape(raw)
txt = re.sub(r'<script[^>]*>.*?</script>', ' ', txt, flags=re.S | re.I)
txt = re.sub(r'<style[^>]*>.*?</style>', ' ', txt, flags=re.S | re.I)
txt = re.sub(r'<[^>]+>', ' ', txt)
txt = txt.replace('\xa0', ' ').replace('\u202f', ' ').replace('\u00ad', '')
txt = re.sub(r'\s+', ' ', txt)

NEEDLES = [
    ('Wohnbereich-Um-/Ausbau', 'Um- und Ausbau Ihres Wohnbereichs'),
    ('Bedingung Arbeitsplatz', 'Ihren Arbeitsplatz möglichst barrierefrei und selbständig zu erreichen'),
    ('Abgrenzung Lebensqualität', 'nicht in erster Linie einer besseren Lebensqualität dienen'),
    ('Grenze Wohnungstür', 'vor der Haus- bzw. vor der Wohnungstür'),
]
fails = []
for label, needle in NEEDLES:
    pos = txt.find(needle)
    if pos < 0:
        fails.append(label)
        print(f'FAIL  {label}: NOT FOUND: {needle!r}')
    else:
        print(f'PASS  {label}: …{txt[max(0, pos - 120):pos + len(needle) + 120]}…')

canon = re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', raw)
print('info  canonical:', canon.group(1) if canon else 'kein canonical')
if fails or code != '200':
    print(f'ERGEBNIS: {len(fails)} FAIL(s): {fails}')
    sys.exit(1)
print('ERGEBNIS: alle 4 DRV-Needles PASS — Zitate von der www-Form gedeckt; Normalisierung freigegeben.')
