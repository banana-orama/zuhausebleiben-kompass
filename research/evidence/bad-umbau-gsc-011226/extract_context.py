#!/usr/bin/env python3
"""Extract exact sentences from DIN verbraucherrat + nullbarriere evidence."""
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

print("=== DIN VERBRAUCHERRAT: context around 18040 ===")
txt = clean('din-verbraucherrat-18040.html')
for pat in ['DIN 18040', 'Entwurf', '2023', 'Öffentlich zugängliche', 'Teil 2']:
    for m in re.finditer(re.escape(pat), txt):
        i = m.start()
        print(f"\n[{pat}] …{txt[max(0,i-120):i+320]}…")
        break

print("\n=== NULLBARRIERE: context around numbers ===")
txt2 = clean('nullbarriere-flaechen.html')
for pat in ['120', '150', 'überlagern', 'Bewegungsflächen', 'Titel', 'Ausgabe', '2011']:
    for m in re.finditer(re.escape(pat), txt2):
        i = m.start()
        print(f"\n[{pat}] …{txt2[max(0,i-150):i+250]}…")
        break
