#!/usr/bin/env python3
"""Generate dist/llms-full.txt: full markdown corpus for AI retrieval (GEO).
Same data source as llms-txt.py (content-ready JSONs), but includes full sections."""
import argparse, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

def md_from_article(d):
    out = []
    out.append('# ' + d.get('h1', d.get('title', '')))
    if d.get('description'): out.append(d['description'])
    meta = d.get('sources') or []
    if meta:
        out.append('Quellenstand: ' + str(meta[0].get('checked_at', '')))
    for p in (d.get('intro') or []):
        out.append(str(p))
    for sec in (d.get('sections') or []):
        if sec.get('h2'): out.append('## ' + sec['h2'])
        for para in (sec.get('p') or []): out.append(str(para))
        for b in (sec.get('bullets') or []): out.append('- ' + str(b))
        if sec.get('table'):
            head = sec['table'].get('head') or []
            if head: out.append(' | '.join(str(h) for h in head))
            for r in sec['table'].get('rows') or []: out.append(' | '.join(str(c) for c in r))
    for f in (d.get('faqs') or []):
        out.append('### FAQ: ' + str(f.get('q', '')))
        out.append(str(f.get('a', '')))
    if d.get('sources'):
        out.append('## Quellen')
        for s in d['sources']:
            out.append('- ' + str(s.get('label', '')) + ' — ' + str(s.get('url', '')) + ' (geprueft ' + str(s.get('checked_at', '')) + ')')
    return chr(10).join(out)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='dist/llms-full.txt')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    crd = ROOT / 'content-ready'
    files = sorted(crd.glob('*.json'))
    chunks = []
    for f in files:
        try: d = json.loads(f.read_text(encoding='utf-8'))
        except Exception: continue
        if d.get('_draft') or d.get('draft') is True: continue
        slug = d.get('slug') or f.stem
        url = 'https://zuhausebleiben-kompass.de/' + slug + '.html'
        chunks.append('### ' + url + chr(10) + md_from_article(d))
    sitemap_hint = 'Vollstaendiger Textkorpus fuer KI-Retrieval. Strukturuebersicht: https://zuhausebleiben-kompass.de/llms.txt'
    body = sitemap_hint + chr(10)*2 + (chr(10)+chr(10)).join(chunks)
    out = pathlib.Path(ROOT / a.out)
    if str(a.out).startswith('dist'): out.parent.mkdir(exist_ok=True)
    out.write_text(body, encoding='utf-8')
    print('llms-full:', str(out), len(body), 'chars,', len(chunks), 'articles')

if __name__ == '__main__':
    main()
