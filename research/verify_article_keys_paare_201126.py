#!/usr/bin/env python3
"""Content-support gate: every paare JSON content key must appear in the BUILT launch HTML.
Handles: <sup class=cite> anchors, entity escaping, tag stripping, prose-needle [n] stripping."""
import json, re, sys, html as htmllib
from pathlib import Path

ok = True
def check(name, cond, detail=''):
    global ok
    print(('PASS' if cond else 'FAIL'), '|', name, ('| ' + str(detail)[:100] if detail else ''))
    if not cond: ok = False

art = json.loads(Path('content-ready/hausnotruf-fuer-paare.json').read_text())
raw = Path('dist/hausnotruf-fuer-paare.html').read_text()

# cleanup: drop sup citations, strip tags, unescape, collapse whitespace
t = re.sub(r'<sup[^>]*>.*?</sup>', '', raw, flags=re.S)
t = re.sub(r'<[^>]+>', ' ', t)
t = htmllib.unescape(t)
t = re.sub(r'\s+', ' ', t).lower()

def needle(s):
    s = re.sub(r'\[\d\]', '', s)          # strip bare [n] markers on the needle side
    s = htmllib.unescape(s)
    return re.sub(r'\s+', ' ', s).strip().lower()

misses = []
def present(label, s, min_len=15):
    n = needle(s)
    if len(n) < min_len:
        return
    if n not in t:
        misses.append((label, n[:90]))

for p in art['intro']:
    present('intro', p)
for i, sec in enumerate(art['sections']):
    present(f'sec{i}.heading', sec['heading'], 5)
    for p in sec.get('paragraphs', []):
        present(f'sec{i}.p', p)
    tbl = sec.get('table')
    if tbl:
        for h in tbl['headers']:
            present(f'sec{i}.th', h, 5)
        for r, row in enumerate(tbl['rows']):
            for c, cell in enumerate(row):
                present(f'sec{i}.r{r}c{c}', cell)
    for p in sec.get('paragraphs_after', []):
        present(f'sec{i}.p_after', p)
    for b in sec.get('bullets', []):
        present(f'sec{i}.li', b)
for f in art['faqs']:
    present('faq.q', f['question'], 5)
    present('faq.a', f['answer'])
check('all JSON content keys appear in built HTML', not misses, f'{len(misses)} misses: ' + '; '.join(m[1][:40] for m in misses[:6]))

# structural asserts
check('figure with svg present', 'hausnotruf-paare-konstellationen.svg' in raw)
check('image alt attribute non-empty', re.search(r'<img[^>]*alt="Schema-Grafik[^"]{50,}"', raw) is not None)
check('caption marks KI-Illustration', 'KI-unterstützt' in raw)
check('sources section lists 8 sources', len(re.findall(r'<li id="source-\d"', raw)) == 8)
check('related section has 3 cluster links', raw.count('class="related"') == 1 and len(re.findall(r'hausnotruf-(kosten-anbieter-vergleich|alarm-ablauf|angehoerige-einrichten)\.html', raw)) >= 3)
check('exactly one h1', len(re.findall(r'<h1[ >]', raw)) == 1)
check('robots index,follow (launch build)', 'name="robots" content="index,follow"' in raw)
check('canonical is absolute public URL', 'rel="canonical" href="https://zuhausebleiben-kompass.de/hausnotruf-fuer-paare.html"' in raw)
check('no partner markers on this page', 'data-partner-placement' not in raw)
check('no stale preview copy', ('noch nicht eingerichtet' not in t) and ('im Aufbau. Noch keine' not in t))

print('\nRESULT:', 'ALL PASS' if ok else 'FAILURES PRESENT')
sys.exit(0 if ok else 1)
