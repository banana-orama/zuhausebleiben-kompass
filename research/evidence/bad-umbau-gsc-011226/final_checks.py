#!/usr/bin/env python3
"""Final checks: mobil-bleiben edition date, seniorbad publisher."""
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

txt = clean('mobil-bleiben-bad-planung.html')
print("=== mobil-bleiben: edition/status mentions ===")
for pat in ['2011', '2023', 'Norm-Entwurf', 'Ausgabe', 'Planungshilfe']:
    for m in re.finditer(re.escape(pat), txt):
        i = m.start()
        print(f"\n[{pat}] …{txt[max(0,i-130):i+260]}…")
        break

raw = open('seniorbad-dusche-masse.html', encoding='utf-8', errors='replace').read()
print("\n=== seniorbad publisher hints ===")
for m in re.finditer(r'>([^<>]{0,60}(?:GmbH|AG|e\.K\.|Umsatzsteuer)[^<>]{0,80})<', raw):
    print(repr(m.group(1)))
for m in re.finditer(r' impressed|betrieben|Anbieter|impresum|Impressum', raw[:100000]):
    pass
mm = re.search(r'Impressum', raw)
if mm:
    seg = raw[mm.start():mm.start()+600]
    print(re.sub(r'<[^>]+>', ' ', seg)[:400])
