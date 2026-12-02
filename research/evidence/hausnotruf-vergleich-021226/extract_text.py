#!/usr/bin/env python3
"""Strip tags from fetched Verband pages, decode entities, and print price-relevant lines."""
import re, sys, html as htmllib, pathlib

D = pathlib.Path(__file__).resolve().parent

def clean(p: pathlib.Path) -> str:
    t = p.read_text(encoding='utf-8', errors='replace')
    t = re.sub(r'<script[^>]*>.*?</script>', ' ', t, flags=re.S|re.I)
    t = re.sub(r'<style[^>]*>.*?</style>', ' ', t, flags=re.S|re.I)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = htmllib.unescape(t)
    t = t.replace('\u00ad', '')  # soft hyphen
    t = re.sub(r'[ \t\r\f\v]+', ' ', t)
    t = re.sub(r'\n\s*\n+', '\n', t)
    return t

NEEDLES = re.compile(r'(Euro|EUR|€|Preis|kosten|Kosten|Monat|Tarif|Grundsicherheit|Basispaket|pauschal|regional|Regionalverband|Abruf|Stand|Wartung|Installat)', re.I)

for name in ['malteser_hausnotruf.html', 'drk_hausnotruf.html', 'asb_pflege_zuhause.html',
             'caritas_glossar.html', 'drk_rhein_kreisverband.html', 'johanniter_hausnotruf.html']:
    p = D / name
    if not p.exists():
        continue
    txt = clean(p)
    print(f"\n######## {name} ({len(txt)} chars) ########")
    lines = [l.strip() for l in txt.split('\n')]
    hits = [l for l in lines if NEEDLES.search(l)]
    shown = 0
    seen = set()
    for l in hits:
        k = l[:80]
        if k in seen:
            continue
        seen.add(k)
        if 12 < len(l) < 400:
            print('  |', l)
            shown += 1
        if shown > 40:
            print('  ...truncated...')
            break
