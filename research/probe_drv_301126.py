#!/usr/bin/env python3
"""DRV-Probe 2 (30.11.2026): echte Homepage-Root + Wayback-CDX-Klassifikation.

000 im Link-Check = Verbindungsfehler. WAF-vs-Tod trennen:
 - curl auf Root/https-Varianten
 - Wayback-CDX: letzter Snapshot der Ziel-URL (lebt die Seite in der Wayback?)
"""
import subprocess

UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
URL = 'https://deutsche-rentenversicherung.de/DRV/DE/Reha/Berufliche-Reha/berufliche-reha.html'

for label, u in [
    ('Root https://www.', 'https://www.deutsche-rentenversicherung.de/'),
    ('Root ohne www', 'https://deutsche-rentenversicherung.de/'),
    ('Ziel-URL erneut', URL),
]:
    r = subprocess.run(['curl', '-sS', '-A', UA, '-o', '/dev/null', '-w', '%{http_code}',
                        '--max-time', '30', '-L', u], capture_output=True, text=True)
    err = r.stderr.strip().splitlines()[-1] if r.stderr.strip() else ''
    print(f"{r.stdout.strip()}  {label}  {u}  {err[:110]}")

r = subprocess.run(['curl', '-sS', '--max-time', '30',
                    'http://archive.org/wayback/available?url=' + URL],
                   capture_output=True, text=True)
print('WAYBACK:', r.stdout[:400])
