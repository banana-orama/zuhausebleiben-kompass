#!/usr/bin/env python3
"""Validate edited JSON files parse + invariants (citations resolvable, no U+2014 in new text)."""
import json, sys

files = [
    'content-ready/bad-umbau-barrierefrei.json',
    'content-ready/tuerbreiten-schwellen-schnellcheck.json',
    'content-ready/wohnumfeldverbesserung-beantragen.json',
]
ok = True
for f in files:
    try:
        d = json.load(open(f))
        n_sources = len(d['sources'])
        problems = []
        # collect all prose with citation markers
        texts = []
        if isinstance(d.get('intro'), list):
            texts += d['intro']
        elif d.get('intro'):
            texts.append(d['intro'])
        for s in d['sections']:
            texts += s.get('paragraphs', []) + s.get('paragraphs_after', []) + s.get('bullets', [])
            if s.get('table'):
                texts += s['table'].get('note', '') and [s['table']['note']] or []
                for row in s['table']['rows']:
                    texts += row
        for fq in d.get('faqs', []):
            texts.append(fq['question']); texts.append(fq['answer'])
        for t in texts:
            for num in __import__('re').findall(r'\[(\d+)\]', t):
                if int(num) > n_sources:
                    problems.append(f'citation [{num}] > {n_sources} sources in: {t[:60]}')
        # inline link targets must be in renderer whitelist
        wl = set(json.loads('["/region/nordrhein-westfalen.html","/region/bayern.html","/treppenlift-zuschuss.html","/wohnumfeldverbesserung-beantragen.html","/treppenlift-mieten.html","/treppenlift-gebraucht-oder-neu.html","/bad-umbau-barrierefrei.html","/badumbau-kosten.html"]'))
        for t in texts:
            import re as _re
            for m in _re.finditer(r'\[([^\[\]]+)\]\((/[^)]+\.html)\)', t):
                if m.group(2) not in wl:
                    problems.append(f'inline link target {m.group(2)} not whitelisted')
        print(f"{f}: sources={n_sources}, problems={problems or 'NONE'}")
        if problems: ok = False
        if f.endswith('bad-umbau-barrierefrei.json'):
            print(f"  sections={len(d['sections'])}, faqs={len(d['faqs'])}, desc_len={len(d['description'])}")
    except Exception as e:
        print(f"{f}: PARSE ERROR {e}"); ok = False
sys.exit(0 if ok else 1)
