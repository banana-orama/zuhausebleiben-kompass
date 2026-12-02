#!/usr/bin/env python3
"""Round 2: Johanniter kosten page, DRK national context, Malteser price link target."""
import re, html as htmllib, pathlib

D = pathlib.Path(__file__).resolve().parent

def clean(p: pathlib.Path) -> str:
    t = p.read_text(encoding='utf-8', errors='replace')
    t = re.sub(r'<script[^>]*>.*?</script>', ' ', t, flags=re.S|re.I)
    t = re.sub(r'<style[^>]*>.*?</style>', ' ', t, flags=re.S|re.I)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = htmllib.unescape(t)
    t = t.replace('\u00ad', '')
    t = re.sub(r'[ \t\r\f\v]+', ' ', t)
    return t

# 1) Johanniter kosten page: all lines with numbers/price context
t = clean(D / 'johanniter_kosten.html')
print('######## johanniter_kosten.html ########')
for l in t.split('\n'):
    l = l.strip()
    if re.search(r'(Euro|EUR|€|\d+[,.]\d+|Preis|Basispaket|Vertrag|Monat|monatlich|künd|Verwaltungspauschale|Eigenanteil|Pflegekasse)', l) and 15 < len(l) < 400:
        print('  |', l)

# 2) DRK national: context around Basispaket/Kosten
print('\n######## drk_hausnotruf.html (Basispaket/Kosten context) ########')
t2 = clean(D / 'drk_hausnotruf.html')
flat = re.sub(r'\n+', ' | ', t2)
for m in re.finditer(r'(Basispaket|Leistungen und Kosten)', flat):
    s = max(0, m.start() - 200)
    print('  ...', flat[s:m.start() + 600].replace(' | ', ' § '), '\n')
    break

# 3) Malteser: find the price comparison link target
print('\n######## malteser price-link targets ########')
raw = (D / 'malteser_hausnotruf.html').read_text(encoding='utf-8', errors='replace')
for m in re.finditer(r'href="([^"]*)"[^>]*>([^<]{0,80}(?:Preis|Leistung|vergleichen|Tarif)[^<]{0,80})', raw, re.I):
    print('  ', m.group(1), '=>', m.group(2).strip())
for m in set(re.findall(r'/hausnotruf/[a-z\-]*(?:preis|tarif|kost)[a-z\-]*', raw, re.I)):
    print('  candidate path:', m)
