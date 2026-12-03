#!/usr/bin/env python3
"""Content-support gate (03.12.2026 Empf. 5): bad-umbau-barrierefrei JSON keys vs. BUILT launch HTML.
Handles: <sup class=cite> anchors, entity escaping, tag stripping, needle-side [n] stripping.
Run AFTER npm run build:launch (expects LAUNCH dist)."""
import json, re, sys, html as htmllib
from pathlib import Path

ok = True
def check(name, cond, detail=''):
    global ok
    print(('PASS' if cond else 'FAIL'), '|', name, ('| ' + str(detail)[:110] if detail else ''))
    if not cond: ok = False

art = json.loads(Path('content-ready/bad-umbau-barrierefrei.json').read_text())
raw = Path('dist/bad-umbau-barrierefrei.html').read_text()

t = re.sub(r'<sup[^>]*>.*?</sup>', '', raw, flags=re.S)
t = re.sub(r'<[^>]+>', ' ', t)
t = htmllib.unescape(t)
t = re.sub(r'\s+', ' ', t).lower()
t = re.sub(r'\s+([.,;:!?»«“”])', r'\1', t)   # renderer leaves a space before punctuation after inline links

def needle(s):
    s = re.sub(r'\[\d+\]', '', s)
    s = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)   # markdown link -> link text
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
        if tbl.get('note'):
            present(f'sec{i}.note', tbl['note'])
    for p in sec.get('paragraphs_after', []):
        present(f'sec{i}.p_after', p)
    for b in sec.get('bullets', []):
        present(f'sec{i}.li', b)
for f in art['faqs']:
    present('faq.q', f['question'], 5)
    present('faq.a', f['answer'])
check('all JSON content keys appear in built HTML', not misses, f'{len(misses)} misses: ' + '; '.join(m[1][:40] for m in misses[:6]))

# the three NEW pieces of Empf. 5 explicitly:
check('new: door rule paragraph present (body)', 'drehflügeltüren dürfen nicht ins bad hinein schlagen' in t)
check('new: 2-%-Gefälle Dusche als Bewegungsfläche present', 'zugleich als bewegungsfläche für das wc' in t)
check('new: 3-Fragen-Schnell-Check FAQ present', 'prüfen sie drei fragen, bevor sie ein angebot anfordern' in t)
check('new: official norm text attributed (5.5.2/2011-09)', 'abschnitt 5.5.2 der fassung 2011-09' in t)
check('new: table note upgraded to official Planungsgrundlagen', 'planungsgrundlagen des bayerischen staatsministeriums' in t)

# structural asserts
check('sources section lists 12 sources', len(re.findall(r'<li id="source-\d+"', raw)) == 12)
check('new source URLs present', 'barrierefreie-immobilie.de/barrierefreies-wohnen/innenraeume/bad/barrierefreie-badplanung' in raw and 'nullbarriere.de/din18040-2-bad.htm' in raw and 'stmb.bayern.de/assets/stmi/buw/baurechtundtechnik/planungsgrundlagen_barrierefreies_bauen.pdf' in raw)
check('figure with svg present', 'bad-planung.svg' in raw)
check('image alt attribute non-empty', re.search(r'<img[^>]*alt="[^"]{30,}"', raw) is not None)
check('caption marks KI-Illustration', 'KI-Illustration' in raw)
check('exactly one h1', len(re.findall(r'<h1[ >]', raw)) == 1)
check('robots index,follow (launch build)', 'name="robots" content="index,follow"' in raw)
check('canonical is absolute public URL', 'rel="canonical" href="https://zuhausebleiben-kompass.de/bad-umbau-barrierefrei.html"' in raw)
check('citation targets resolve: no [10]/[11]/[12] left as bare text in prose sup-free text', not re.search(r'\[1[012]\]', re.sub(r'<sup[^>]*>.*?</sup>', '', raw, flags=re.S)))
check('related section present', 'class="related"' in raw)

print('\nRESULT:', 'ALL PASS' if ok else 'FAILURES PRESENT')
sys.exit(0 if ok else 1)
