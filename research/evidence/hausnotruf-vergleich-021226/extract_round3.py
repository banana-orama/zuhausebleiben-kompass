#!/usr/bin/env python3
"""Round 3: Malteser kosten page price table, DRK exact wording, Verband price rows."""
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

# 1) Malteser kosten page: price context
t = clean(D / 'malteser_kosten.html')
print('######## malteser_kosten.html ########')
for l in t.split('\n'):
    l = l.strip()
    if re.search(r'(Euro|EUR|€|\d+[,.]\d+|Grundsicherheit|Komplettsicherheit|monatlich|Installations|Zuschuss)', l) and 10 < len(l) < 400:
        print('  |', l)
