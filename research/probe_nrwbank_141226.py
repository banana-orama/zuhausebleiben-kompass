#!/usr/bin/env python3
"""NRW.BANK-Needle-Diagnose 14.12.2026: Kontext um 220.000 / Darlehen / zins*."""
import html as htmllib
import re

EV = '/Users/mac/agentic-business/barrierefrei-leads/research/evidence'
raw = open(f'{EV}/foerder-141226-nrwbank.html', 'rb').read()
txt = raw.decode('utf-8', errors='replace')
txt = htmllib.unescape(txt)
txt = re.sub(r'<script[^>]*>.*?</script>', ' ', txt, flags=re.S | re.I)
txt = re.sub(r'<style[^>]*>.*?</style>', ' ', txt, flags=re.S | re.I)
txt = re.sub(r'<[^>]+>', ' ', txt)
txt = txt.replace('\xa0', ' ').replace('\u202f', ' ').replace('\u00ad', '')
txt = re.sub(r'\s+', ' ', txt)

print('--- Kontext um 220.000 ---')
for m in re.finditer(r'220\.000', txt):
    a = max(0, m.start() - 260)
    print(f'…{txt[a:m.start() + 260]}…')
    print()

print('--- Kontexte um „insgünstige“ (Substring-Fallback) ---')
for m in re.finditer(r'insgünstige', txt):
    a = max(0, m.start() - 200)
    print(f'…{txt[a:m.start() + 200]}…')
    print()

print('--- Häufigkeit „Darlehen“:', len(re.findall(r'Darlehen', txt)), '---')
print('--- „zins“-Treffer (case-insensitiv):', len(re.findall(r'zins', txt, re.I)), '---')
for m in list(re.finditer(r'[Zz]ins\w*', txt))[:12]:
    a = max(0, m.start() - 120)
    print(f'…{txt[a:m.start() + 140]}…')
    print()
