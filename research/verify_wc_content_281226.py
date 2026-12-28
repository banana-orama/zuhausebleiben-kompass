#!/usr/bin/env python3
"""Content-Support-Gate für wc-hoeher-setzen (28.12.2026).
Prüft gegen den LAUNCH-Build (dist): JSON-vs-HTML-Vollständigkeit aller
unterstützten Schlüssel, Needles, Absenzen, robots/canonical/title, TOC-Anker,
Early-CTA, Related-Links (cross-links Front-Position auf bad-umbau-barrierefrei),
Quellen/Sups, Bild-Asset, llms/llms-full/RSS/Sitemap, JSON-LD, §61-Flip-Sicherheit."""
import json, re, sys, xml.etree.ElementTree as ET
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
ART = json.loads((ROOT / 'content-ready/wc-hoeher-setzen.json').read_text(encoding='utf-8'))
PAGE = (DIST / 'wc-hoeher-setzen.html').read_text(encoding='utf-8')

fails = []
def check(name, ok, detail=''):
    (print(f'  PASS {name}') if ok else fails.append(f'{name} :: {detail}'))

def strip_html(h):
    h = unescape(h)
    h = re.sub(r'<sup[^>]*>.*?</sup>', '', h, flags=re.S)
    h = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', h, flags=re.S | re.I)
    h = re.sub(r'<[^>]+>', ' ', h)
    h = re.sub(r'\s+', ' ', h)
    h = re.sub(r'\s+([.,;:!?])', r'\1', h)
    return h

def norm_json(s):
    s = re.sub(r'\[([a-zA-Z0-9äöüÄÖÜß &/–-]+)\]\((/[^)]+)\)', r'\1', s)
    s = re.sub(r'\[\d+\]', '', s)
    s = re.sub(r'\s+', ' ', s)
    s = re.sub(r'\s+([.,;:!?])', r'\1', s)
    return s.strip()

BODY = strip_html(PAGE)

# 1 robots/canonical/title/H1
check('robots index,follow', '<meta name="robots" content="index,follow">' in PAGE)
check('canonical absolute', 'href="https://zuhausebleiben-kompass.de/wc-hoeher-setzen.html"' in PAGE)
m = re.search(r'<title>(.*?)</title>', PAGE)
check('title <=65', m and len(m.group(1)) <= 65, f'len={m and len(m.group(1))}')
check('exakt 1 H1', PAGE.count('<h1') == 1)
d = re.search(r'name="description" content="([^"]*)"', PAGE)
check('description <=160', d and len(d.group(1)) <= 160, f'len={d and len(d.group(1))}')

# 2 JSON-vs-HTML coverage
prose = [p for p in ART['intro']]
for s in ART['sections']:
    prose.append(s['heading'])
    prose += s.get('paragraphs', [])
    for b in s.get('bullets', []):
        prose.append(b)
    t = s.get('table')
    if t:
        prose += t.get('headers', [])
        for row in t.get('rows', []):
            prose += row
        if t.get('note'):
            prose.append(t['note'])
BODY_NONUM = re.sub(r'\s*\[\d+\]', '', BODY)
miss = [norm_json(x)[:80] for x in prose if norm_json(x) and norm_json(x) not in BODY and norm_json(x) not in BODY_NONUM]
check(f'JSON-vs-HTML coverage ({len(prose)} Strings)', not miss, f'{len(miss)} missing: {miss[:4]}')

faq_miss = []
for f in ART['faqs']:
    if norm_json(f['question']) not in BODY: faq_miss.append('Q: ' + f['question'][:60])
    if norm_json(f['answer']) not in BODY: faq_miss.append('A: ' + f['answer'][:60])
check(f'FAQ coverage ({len(ART["faqs"])} je Q+A)', not faq_miss, str(faq_miss[:3]))

# 3 Anker/TOC
for i in range(1, len(ART['sections']) + 1):
    if f'id="abschnitt-{i}"' not in PAGE:
        fails.append(f'TOC-Anker abschnitt-{i} fehlt')
check('Sektions-Anker 1..%d' % len(ART['sections']), all(f'id="abschnitt-{i}"' in PAGE for i in range(1, len(ART['sections']) + 1)))
half = (len(ART['sections']) + 1) // 2
check('TOC cols Struktur (zwei Hälften, start=%d)' % (half + 1),
      'article-toc-cols' in PAGE and f'start="{half + 1}"' in PAGE)

# 4 Quellen/Sups
check('Quellen-Sektion', PAGE.count('class="sources"') == 1 and '2026-12-28' in PAGE)
for n in range(1, 10):
    if f'id="source-{n}"' not in PAGE:
        fails.append(f'Quellen-Anker source-{n} fehlt')
sup_nums = set(re.findall(r'<a href="#source-(\d+)"', PAGE))
check('Sups 1-9 alle verlinkt', sup_nums == {str(i) for i in range(1, 10)}, f'got {sorted(sup_nums, key=int)}')

# 5 Bild
img = re.search(r'<img[^>]*wc-hoeher-setzen\.svg[^>]*>', PAGE)
check('Bild eingebaut', img is not None)
if img:
    check('Bild width/height', 'width=' in img.group(0) and 'height=' in img.group(0))
check('SVG-Asset im dist', (DIST / 'assets/images/wc-hoeher-setzen.svg').exists())
ET.parse(DIST / 'assets/images/wc-hoeher-setzen.svg')
check('SVG XML valide', True)

# 6 Early-CTA (specialMap: badumbau-angebote-vergleichen)
check('Early-CTA Ziel badumbau-angebote-vergleichen', 'href="https://zuhausebleiben-kompass.de/badumbau-angebote-vergleichen.html"' in PAGE)
check('Early-CTA Label', 'Angebote für den WC-Umbau vergleichen' in PAGE)

# 7 Related: WC-Seite 3 bad-Related; bad-umbau-barrierefrei Front-Position wc
rel = re.search(r'<section class="related">(.*?)</section>', PAGE, re.S)
rel3 = re.findall(r'href="https://zuhausebleiben-kompass\.de/([a-z-]+)\.html"', rel.group(1)) if rel else []
check('Related-Liste 3 Einträge', len(rel3) == 3, str(rel3))
bad_set = {'bad-umbau-barrierefrei', 'badumbau-kosten', 'badumbau-angebote-vergleichen', 'badumbau-mietwohnung',
           'bodengleiche-dusche-altbau', 'wanne-zur-dusche', 'hilfsmittel-dusch-wc-uebernahme', 'wc-hoeher-setzen', 'treppenlift-zuschuss'}
leak = [x for x in rel3 if x not in bad_set]
check('Related bleibt im bad-Cluster', not leak, str(leak))
bpage = (DIST / 'bad-umbau-barrierefrei.html').read_text(encoding='utf-8')
brel = re.search(r'<section class="related">(.*?)</section>', bpage, re.S)
blinks = re.findall(r'href="https://zuhausebleiben-kompass\.de/([a-z-]+)\.html"', brel.group(1)) if brel else []
check('cross-links Front-Position wc auf bad-umbau', blinks[:1] == ['wc-hoeher-setzen'], str(blinks))

# 8 llms / llms-full / RSS / Sitemap
llms = (DIST / 'llms.txt').read_text(encoding='utf-8')
check('llms.txt Eintrag', 'wc-hoeher-setzen' in llms)
llmsfull = (DIST / 'llms-full.txt').read_text(encoding='utf-8')
frag = norm_json(ART['intro'][0])[:120]
sech1 = ART['sections'][0]['heading']
tfh = ART['sections'][0]['table']['headers'][0]
tnote = ART['sections'][0]['table']['note']
faq1 = norm_json(ART['faqs'][0]['answer'])[:100]
check('llms-full: 6 Dauer-Asserts', all(x in llmsfull for x in
      ['# ' + ART['h1'], sech1, frag[:80], tfh, tnote[:60], faq1[:60]]),
      [x[:40] for x in ['# ' + ART['h1'], sech1, frag[:80], tfh, tnote[:60], faq1[:60]] if x not in llmsfull])
rss = (DIST / 'rss.xml').read_text(encoding='utf-8')
check('RSS Item', 'wc-hoeher-setzen' in rss)
check('RSS 50 Items', rss.count('<item>') == 50, rss.count('<item>'))
sm = (DIST / 'sitemap.xml').read_text(encoding='utf-8')
check('Sitemap enthält Artikel', 'wc-hoeher-setzen.html' in sm)
check('Sitemap 72 locs', sm.count('<loc>') == 72, sm.count('<loc>'))

# 9 JSON-LD
ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', PAGE, re.S)
ok = False
for blob in ld:
    try:
        g = json.loads(blob)
        types = [x.get('@type') for x in g.get('@graph', [g])]
        if {'Article', 'FAQPage', 'BreadcrumbList'} <= set(types): ok = True
    except Exception:
        pass
check('JSON-LD Article/FAQPage/BreadcrumbList', ok)

# 10 Absenzen + Partner-Marker + §61-Flip-Sicherheit
for bad in ['Testsieger', 'nur heute', 'beste Garantie', 'data-partner-placement',
            'awin1.com', '4.000 €/WE', '7,50', 'Referentenentwurf']:
    check(f'Absenz {bad!r}', bad not in PAGE)

# 11 Kernzahlen im HTML (Wortlaut des Artikels, case-normalisiert)
lb = BODY.lower()
for needle in ['20 bis 150 euro', '10 vom hundert des abgabepreises', 'mindestens 5 euro', 'höchstens 10 euro',
               '4.180 euro je maßnahme', '16.720 euro', '46 bis 48 zentimeter', '40 bis 42', '120 × 120 cm',
               '1.500 euro inklusive montage', '800 bis 1.300', '2.500 bis 6.000']:
    check(f'Kernzahl {needle!r}', needle in lb)

print()
if fails:
    print(f'{len(fails)} FAILS:')
    for f in fails: print('  FAIL', f)
    sys.exit(1)
print('ALL PASS — Content-Support-Gate wc-hoeher-setzen')
