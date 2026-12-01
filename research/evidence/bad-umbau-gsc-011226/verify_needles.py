#!/usr/bin/env python3
"""Verify DIN 18040-2 key measures verbatim in fetched evidence pages."""
import html as htmllib
import re, sys

def clean(path):
    raw = open(path, encoding='utf-8', errors='replace').read()
    raw = raw.replace('\u00ad', '')  # soft hyphens
    txt = re.sub(r'<script[^>]*>.*?</script>', ' ', raw, flags=re.S | re.I)
    txt = re.sub(r'<style[^>]*>.*?</style>', ' ', txt, flags=re.S | re.I)
    txt = re.sub(r'<!--.*?-->', ' ', txt, flags=re.S)
    txt = re.sub(r'<[^>]+>', ' ', txt)
    txt = htmllib.unescape(txt)
    txt = re.sub(r'\s+', ' ', txt)
    return txt

def check(path, needles):
    txt = clean(path)
    print(f"\n=== {path} ({len(txt)} chars cleaned) ===")
    ok = 0
    for n in needles:
        hit = n in txt
        ok += hit
        print(f"  {'PASS' if hit else 'FAIL'}  {n!r}")
    print(f"  {ok}/{len(needles)} needles found")

check('mobil-bleiben-bad-planung.html', [
    '120 × 120', '150 × 150', 'DIN 18040-2',
    'Bewegungsfläche', 'Tür',
])
check('nullbarriere-flaechen.html', [
    'Bewegungsflächen', 'DIN 18040-2', 'überlagern',
])
check('din-verbraucherrat-18040.html', [
    'DIN 18040', 'Barrierefreies Bauen', 'Entwurf',
])
check('dinmedia-18040-2.html', [
    '18040-2', 'Wohnungen', 'Barrierefreies Bauen',
])

# Context snippets for the key numbers in mobil-bleiben
txt = clean('mobil-bleiben-bad-planung.html')
for pat in ['120 × 120', '150 × 150', 'mindestens 80', '90 cm', '2 cm']:
    i = txt.find(pat)
    if i >= 0:
        print(f"\nSNIPPET [{pat}]: …{txt[max(0,i-160):i+200]}…")
    else:
        print(f"\nSNIPPET [{pat}]: NOT FOUND")

# Publisher of mobil-bleiben (trust check)
for pat in ['impressum', 'Herausgeber', 'initiiert', '©']:
    i = txt.lower().find(pat.lower())
    if i >= 0:
        print(f"\nMOBIL-BLEIBEN [{pat}]: …{txt[max(0,i-100):i+260]}…")
