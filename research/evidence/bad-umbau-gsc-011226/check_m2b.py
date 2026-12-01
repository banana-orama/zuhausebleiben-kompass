#!/usr/bin/env python3
"""Grep bauhaus + seniorbad for m2 faustwerte and the exact measure sentences."""
import html as htmllib
import re

def clean(path):
    raw = open(path, encoding='utf-8', errors='replace').read()
    raw = raw.replace('\u00ad', '')
    txt = re.sub(r'<script[^>]*>.*?</script>', ' ', raw, flags=re.S | re.I)
    txt = re.sub(r'<style[^>]*>.*?</style>', ' ', txt, flags=re.S | re.I)
    txt = re.sub(r'<!--.*?-->', ' ', txt, flags=re.S)
    txt = re.sub(r'<[^>]+>', ' ', txt)
    txt = htmllib.unescape(txt)
    return re.sub(r'\s+', ' ', txt)

for path in ['bauhaus-info-barrierefreies-bad.html', 'seniorbad-dusche-masse.html']:
    txt = clean(path)
    print(f"\n=== {path} ({len(txt)} cleaned) ===")
    pats = ['4,5', '4.5 m', '8 m²', '8 Quadratmeter', '8 qm', '120 × 120', '120 x 120', '150 × 150', '150 x 150', 'DIN 18040-2', '80 cm', '90 cm']
    for pat in pats:
        m = re.search(re.escape(pat), txt)
        if m:
            i = m.start()
            print(f"[{pat}] …{txt[max(0,i-140):i+220]}…")
        else:
            print(f"[{pat}] NOT FOUND")

print("\n=== NULLBARRIERE GMBH NAME ===")
raw = open('nullbarriere-impressum.html', encoding='utf-8', errors='replace').read()
m = re.search(r'([\w\- &.]+GmbH[^<]{0,60})', raw)
for mm in re.finditer(r'>([^<>]{0,80}GmbH[^<>]{0,80})<', raw):
    print(repr(mm.group(1)))
