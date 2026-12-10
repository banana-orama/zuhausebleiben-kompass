#!/usr/bin/env python3
# Build-Gate Region Brandenburg (10.12.2026) — gegen LAUNCH-dist
# JSON-vs-HTML-Vollständigkeit, Meta/Robots/Canonical, Kern-Needles, Absenzen,
# 90%-Kontext-Check, Hub/Sitemap, CTAs/Related absolut, checked_at-Ehrlichkeit.
import json, re, sys, html
from pathlib import Path

FAILS = []
def check(name, ok, detail=''):
    print(('PASS' if ok else 'FAIL') + f'  {name}' + (f'  [{detail}]' if detail else ''))
    if not ok: FAILS.append(name)

D = Path('dist')
d = json.load(open('data/region-brandenburg.json'))
raw = (D / 'region' / 'brandenburg.html').read_text()

# bereinigter Seitentext: Tags strippen, Entities dekodieren, Zitate/Whitespace normalisieren
text = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', raw)
text = re.sub(r'(?s)<[^>]+>', ' ', text)
text = html.unescape(text).replace('\u00ad', '')
text_norm = re.sub(r'\s+', ' ', text)
# JSON-seitige Normalisierung: Markdown-Links -> Linktext, WS-Collapse
def norm_json(s):
    s = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)
    return re.sub(r'\s+', ' ', s)

# ---- 1. JSON-vs-HTML Vollständigkeit (alle String-Blätter) ----
# Sonderwege (Saarland-Pattern): teaser -> Hub-Karte, description -> Meta-Attribut,
# slug/url -> href-Fragmente. Die drei Wege werden nach dem Walk separat gecheckt.
missing = []
def walk(v, path):
    if isinstance(v, str):
        parts = path.split('.')
        key = parts[-1].split('[')[0]
        if key in ('slug', 'url', 'teaser', 'description'): return
        n = norm_json(v).strip()
        if len(n) < 4: return
        if n not in text_norm:
            missing.append((path, n[:70]))
    elif isinstance(v, list):
        for i, x in enumerate(v): walk(x, f'{path}[{i}]')
    elif isinstance(v, dict):
        for k, x in v.items(): walk(x, f'{path}.{k}')
walk(d, 'root')
check('JSON-vs-HTML: alle Text-Strings im HTML', not missing, f'{len(missing)} missing: {missing[:4]}')
hrefs = re.findall(r'href="([^"]+)"', raw)
for sl in ['treppenlift-zuschuss', 'wohnumfeldverbesserung-beantragen', 'treppenlift-mietwohnung'] + \
          [s['url'] for s in d['sources']]:
    check('href: ' + sl.split('/')[-1][:50], any(sl in h for h in hrefs))

# ---- 2. Meta/Robots/Canonical (LAUNCH: index,follow) ----
m = re.search(r'<title>([^<]+)</title>', raw)
check('title = d.title + Suffix', m and m.group(1) == d['title'] + ' — ZuhauseBleiben Kompass', m.group(1) if m else '')
m = re.search(r'<meta name="description" content="([^"]+)"', raw)
check('desc = d.description', m and m.group(1) == d['description'])
m = re.search(r'<meta name="robots" content="([^"]+)"', raw)
check('robots index,follow (LAUNCH)', m and m.group(1) == 'index,follow', m.group(1) if m else '')
check('canonical host', 'href="https://zuhausebleiben-kompass.de/region/brandenburg.html"' in raw)

# ---- 3. Struktur: Sektionen/FAQ/Quellen/CTAs ----
secs = re.findall(r'id="abschnitt-(\d+)"', raw)
check('10 Sektions-Anker 1..10', secs == [str(i) for i in range(1, 11)], str(secs))
check('6 FAQs als details', raw.count('<details>') == 6, f'{raw.count("<details>")}')
src_sec = raw[raw.find('Quellen und offizielle Angaben'):raw.find('<section class="related">')]
srclis = re.findall(r'<li><a href="([^"]+)">', src_sec)
check('12 Quellen-Links', len(srclis) == 12, f'{len(srclis)}')
check('12x checked_at 2026-12-08 im Quellenblock', src_sec.count('geprüft 2026-12-08') == 12)
ctas = re.findall(r'<a class="button" href="([^"]+)">', raw)
check('3 CTAs alle absolut + .html', len(ctas) == 3 and all(c.startswith('https://zuhausebleiben-kompass.de/') and c.endswith('.html') for c in ctas), str(ctas))
rels = re.findall(r'<section class="related">.*?</section>', raw, re.S)
rl = re.findall(r'<a href="([^"]+)">([^<]+)</a>', rels[0]) if rels else []
check('3 Related', len(rl) == 3, str(rl))
check('StandLine mit Prüfdatum 08.12.2026', '08.12.2026' in d['standLine'])
check('article-meta Quellenstand', 'Quellenstand: 2026-12-08' in raw)

# ---- 4. Kern-Needles ----
for n in ['12 000 Euro je Wohnung', '14 000 Euro je Wohnung',
          'Über das geeignete höhenüberwindende Hilfsmittel entscheidet der Einzelfall',
          'Eigenleistung soll mindestens 10 Prozent der Gesamtausgaben betragen',
          'Mieterin oder Mieter von Mietwohnungen',
          '1. Januar 2026', '31. Dezember 2028',
          'Der Einbau von Treppensitzliften ist nicht förderfähig',
          'mindestens 80', 'formlos möglich', 'mindestens einen Pflegestützpunkt',
          'Diesen Zuschuss können Sie nicht mehr beantragen',
          'bis zu 50.000 Euro je Wohneinheit', 'Stand 08.12.2026',
          'Investitionsbank des Landes Brandenburg', 'ILB']:
    check('needle: ' + n[:55], n in text_norm)

# ---- 5. Absenzen (fremde Regionszahlen, Churn; Portal-Echos nur im Warn-Kontext erlaubt) ----
for n in ['7.500 €', '11.250 €', '6.230', '16.480', '32.000 €', '48.000 €', '22.500',
          '34.500', 'MASFG', 'SIKB', 'WoFG SL', '\u00ad']:
    check('absenz: ' + repr(n)[:30], n not in text_norm)
# Portal-Echo-Zahlen: erlaubt NUR (a) mit Nr.-Attribution aus der RL (Konditionen-/Auszahlungs-Zellen)
# oder (b) innerhalb eines Warn-Rahmens (tbl-cap-Warnung, Ehrlichkeits-Sektion)
echo_ok = True
for m in re.finditer(r'(26\.000|bis 14\.000 €|90 %)', text_norm):
    win = text_norm[max(0, m.start() - 240):m.start() + 240]
    framed = ('Nr. 2.2' in win or 'Nr. 2.1' in win or 'Nr. 7.3' in win or
              'widersprechen einander' in win or 'nicht übernommen' in win or
              'überziehen' in win or 'Warnung' in win)
    if not framed:
        echo_ok = False
        print('   Echo-Zahl ohne Rahmen:', text_norm[max(0, m.start()-80):m.start()+120])
check('Portal-Echo-Zahlen nur mit Nr.-Attribution oder Warn-Rahmen', echo_ok)

# ---- 6. 90-Prozent-Kontext (Auszahlung Nr. 7.3 ok; Förderquote nur mit FDB-Attribution) ----
ctxs = [m.start() for m in re.finditer(r'90 Prozent', text_norm)]
ok90 = True
for i, pos in enumerate(ctxs):
    win = text_norm[max(0, pos - 320):pos + 320]
    quota_like = 'förderfähigen Kosten' in win or 'Höhe des Zuschusses' in win
    if quota_like and 'Föderdatenbank' not in win and 'FDB' not in win and '12.02.2024' not in win:
        ok90 = False
        print('   90%-Kontext ohne FDB-Attribution:', text_norm[max(0, pos-80):pos+120])
check('90% nur mit FDB-Attribution oder als Auszahlung', ok90, f'{len(ctxs)} Vorkommen')

# ---- 7. Treppenlift-Ehrlichkeit: keine Land- zahlt-Zusage ----
for n in ['Land Brandenburg zahlt', 'Land zahlt', 'ILB-Zuschuss für den Treppenlift',
          'Treppenlift-Zuschuss vom Land']:
    check('absenz Zusage: ' + n, n not in text_norm)

# ---- 8. Hub (regional.html): Karte + Prosa + noindex ----
hub = (D / 'regional.html').read_text()
htext = re.sub(r'(?s)<[^>]+>', ' ', html.unescape(hub))
htext = re.sub(r'\s+', ' ', htext)
check('hub: Brandenburg-Karte mit Link', 'href="https://zuhausebleiben-kompass.de/region/brandenburg.html"' in hub)
check('hub: Brandenburg-Teaser live', norm_json(d['teaser'])[:60] in htext)
check('hub: Prosa 10 Regionen', 'das Saarland und Brandenburg sind als erste Regionen vollständig recherchiert' in htext)
check('hub: desc aktualisiert', 'Hamburg, Saarland und Brandenburg sind ausgebaut' in hub)
m = re.search(r'<meta name="robots" content="([^"]+)"', hub)
check('hub robots noindex,follow', m and m.group(1) == 'noindex,follow')
check('hub: kein Platzhalter-Text für brandenburg', 'Brandenburg</a></h3><p>Informationen in Vorbereitung' not in hub)

# ---- 9. Sitemap: exakt 10 ausgebauten Regionen ----
sm = (D / 'sitemap.xml').read_text()
locs = re.findall(r'<loc>([^<]+)</loc>', sm)
region_urls = [u for u in locs if '/region/' in u]
expect = {'nordrhein-westfalen', 'bayern', 'sachsen', 'baden-wuerttemberg', 'hessen',
          'niedersachsen', 'mecklenburg-vorpommern', 'hamburg', 'saarland', 'brandenburg'}
got = {u.rsplit('/', 1)[-1].replace('.html', '') for u in region_urls}
check('sitemap exakt 10 Regionen', len(region_urls) == 10 and got == expect, f'{len(region_urls)} {sorted(got)}')
check('sitemap: brandenburg URL exakt', 'https://zuhausebleiben-kompass.de/region/brandenburg.html' in locs)

print()
print('GESAMT:', 'OK — 0 FAILS' if not FAILS else f'{len(FAILS)} FAILS')
sys.exit(0 if not FAILS else 1)
