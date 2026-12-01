#!/usr/bin/env python3
"""Search fetched evidence for m2 faustwerte + nullbarriere ownership."""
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

for path in ['mobil-bleiben-bad-planung.html', 'nullbarriere-flaechen.html', 'din-verbraucherrat-18040.html']:
    txt = clean(path)
    print(f"\n=== {path} ===")
    found = False
    for pat in ['4,5', '4.5', '8 m²', '8 qm', 'Quadratmeter', 'm²', 'qm']:
        for m in re.finditer(re.escape(pat), txt):
            i = m.start()
            snip = txt[max(0, i-100):i+180]
            if 'kB' in snip and pat in ('m²',):  # skip noise like file sizes
                continue
            print(f"[{pat}] …{snip}…")
            found = True
            break

print("\n=== NULLBARRIERE IMPRESSUM ===")
txt = clean('nullbarriere-impressum.html')
print(txt[:1800])
