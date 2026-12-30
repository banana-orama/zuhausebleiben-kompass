#!/usr/bin/env python3
"""Content-Support-Gate für treppenlift-wartung-kosten (25.12.2026).
Prüft gegen den LAUNCH-Build (dist): JSON-vs-HTML-Vollständigkeit aller
unterstützten Schlüssel, Needles, Absenzen, robots/canonical/title, TOC-Anker,
Early-CTA, Related-Links (inkl. cross-links Front-Position auf treppenlift-kosten),
Quellen/Sups, Bild-Asset, llms/llms-full/RSS/Sitemap, JSON-LD."""
import json, re, sys, xml.etree.ElementTree as ET
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
ART = json.loads((ROOT / 'content-ready/treppenlift-wartung-kosten.json').read_text(encoding='utf-8'))
PAGE = (DIST / 'treppenlift-wartung-kosten.html').read_text(encoding='utf-8')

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
check('canonical absolute', 'href="https://zuhausebleiben-kompass.de/treppenlift-wartung-kosten.html"' in PAGE)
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
miss = [norm_json(x)[:80] for x in prose if norm_json(x) and norm_json(x) not in BODY]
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
check('14 Quellen-Einträge', PAGE.count('class="sources"') == 1 and '2026-12-25' in PAGE)
src_cnt = PAGE.count('geprüft 2026-12-25') + PAGE.count('2026-12-25')
for n in range(1, 15):
    if f'id="source-{n}"' not in PAGE:
        fails.append(f'Quellen-Anker source-{n} fehlt')
sup_nums = set(re.findall(r'<a href="#source-(\d+)"', PAGE))
check('Sups 1-14 alle verlinkt', sup_nums == {str(i) for i in range(1, 15)}, f'got {sorted(sup_nums, key=int)}')

# 5 Bild
img = re.search(r'<img[^>]*wartung-jahr\.svg[^>]*>', PAGE)
check('Bild eingebaut', img is not None)
if img:
    check('Bild width/height', 'width=' in img.group(0) and 'height=' in img.group(0))
check('SVG-Asset im dist', (DIST / 'assets/images/treppenlift-wartung-jahr.svg').exists())
ET.parse(DIST / 'assets/images/treppenlift-wartung-jahr.svg')
check('SVG XML valide', True)

# 6 Early-CTA
check('Early-CTA Ziel firmen-vergleich', 'href="https://zuhausebleiben-kompass.de/treppenlift-firmen-vergleich.html"' in PAGE)
check('Early-CTA Label', 'Angebote mit Wartungskosten vergleichen' in PAGE)

# 7 Related: neue Seite 3 lift-Related; treppenlift-kosten Front-Position wartung
rel = re.search(r'<section class="related">(.*?)</section>', PAGE, re.S)
rel3 = re.findall(r'href="https://zuhausebleiben-kompass\.de/([a-z-]+)\.html"', rel.group(1)) if rel else []
check('Related-Liste 3 Einträge', len(rel3) == 3, str(rel3))
kpage = (DIST / 'treppenlift-kosten.html').read_text(encoding='utf-8')
krel = re.search(r'<section class="related">(.*?)</section>', kpage, re.S)
klinks = re.findall(r'href="https://zuhausebleiben-kompass\.de/([a-z-]+)\.html"', krel.group(1)) if krel else []
check('cross-links Front-Position wartung auf treppenlift-kosten', klinks[:1] == ['treppenlift-wartung-kosten'], str(klinks))

# 8 llms / llms-full / RSS / Sitemap
llms = (DIST / 'llms.txt').read_text(encoding='utf-8')
check('llms.txt Eintrag', 'treppenlift-wartung-kosten' in llms)
llmsfull = (DIST / 'llms-full.txt').read_text(encoding='utf-8')
frag = norm_json(ART['intro'][0])[:120].replace('[^d]', '')
sech1 = ART['sections'][0]['heading']
tfh = ART['sections'][1]['table']['headers'][0]   # 30.12: Tabelle in eigene Sektion 2 gesplittet (Citability-Pass)
tnote = ART['sections'][1]['table']['note']
faq1 = norm_json(ART['faqs'][0]['answer'])[:100]
check('llms-full: 6 Dauer-Asserts', all(x in llmsfull for x in
      ['# ' + ART['h1'], sech1, frag[:80], tfh, tnote[:60], faq1[:60]]),
      [x[:40] for x in ['# ' + ART['h1'], sech1, frag[:80], tfh, tnote[:60], faq1[:60]] if x not in llmsfull])
rss = (DIST / 'rss.xml').read_text(encoding='utf-8')
check('RSS Item', 'treppenlift-wartung-kosten' in rss)
check('RSS 50 Items', rss.count('<item>') == 50, rss.count('<item>'))
sm = (DIST / 'sitemap.xml').read_text(encoding='utf-8')
check('Sitemap enthält Artikel', 'treppenlift-wartung-kosten.html' in sm)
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

# 10 Absenzen + Partner-Marker
for bad in ['Testsieger', 'nur heute', 'Referentenentwurf', 'beste Garantie', 'data-partner-placement']:
    check(f'Absenz {bad!r}', bad not in PAGE)

# 11 Cluster-Konsistenz: Related + CTA im lift-Cluster (keine care-Ziele)
bad_rel = [x for x in rel3 if x.startswith(('hausnotruf', 'pflegegrad', 'hilfsmittel', 'rollator', 'verhinderungspflege', 'ueberbrueckung'))]
check('Related bleibt im lift-Cluster', not bad_rel, str(bad_rel))

print()
if fails:
    print(f'{len(fails)} FAILS:')
    for f in fails: print('  FAIL', f)
    sys.exit(1)
print('ALL PASS — Content-Support-Gate treppenlift-wartung-kosten')
