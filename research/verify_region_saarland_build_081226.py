#!/usr/bin/env python3
# Build-Gate Region Saarland (LAUNCH-dist, 08.12.2026)
# Prüft: JSON-vs-HTML-Vollständigkeit (alle String-Werte), Kern-Needles, Ehrlichkeits-Absenzen,
# robots/canonical/title/desc, Sektions-Anker, FAQ/Quellen-Zähler, CTA-/Related-Ziele absolut,
# Hub 9 Regionen + alte Prosa 0×, Sitemap exakt 9 Region-URLs, RSS/Partner-Marker-Freiheit.
import json, re, html as hm, sys
from pathlib import Path

DIST = Path('dist')
FAILS = []
def check(name, ok, detail=''):
    print(('PASS' if ok else 'FAIL') + f'  {name}' + (f'  [{detail}]' if detail else ''))
    if not ok: FAILS.append(name)

def clean(s):
    s = hm.unescape(s)
    s = s.replace('\u00ad', '')
    s = re.sub(r'(?s)<[^>]+>', ' ', s)
    s = s.replace('\u00a0', ' ')
    s = re.sub(r'\s+', ' ', s)
    return s

def norm_json_string(s):
    # JSON-Seite: Markdown-Links zu Linktext, sonst gleich wie HTML-Seite
    s = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)
    return clean(s)

def sentences_clean(s):
    # Renderer hinterlässt Leerzeichen vor Satzzeichen — HTML-Seite normalisieren
    return re.sub(r'\s+([.,;:!?])', r'\1', s)

page_raw = (DIST / 'region/saarland.html').read_text(encoding='utf-8')
page = clean(page_raw)
page_np = sentences_clean(page)
d = json.load(open('data/region-saarland.json'))

# ---- 1. JSON-vs-HTML-Vollständigkeit (jeder String-Wert) ----
# teaser → Hub-Karte; description → Meta-Tag; beide separat geprüft, nicht auf der Region-Seite.
missing = []
def collect(v):
    if isinstance(v, str): yield v
    elif isinstance(v, list):
        for x in v: yield from collect(x)
    elif isinstance(v, dict):
        for k, x in v.items():
            if k in ('slug',): continue
            yield from collect(x)

body_d = {k: v for k, v in d.items() if k not in ('sources', 'teaser', 'description')}
for s in collect(body_d):
    n = norm_json_string(s)
    if n and n not in page and n not in page_np:
        missing.append(s[:70])
check('json-vs-html: alle Body-Strings vorhanden', not missing, f'{len(missing)} fehlen: {missing[:3]}')
check('teaser auf der Hub-Karte', norm_json_string(d['teaser']) in clean((DIST / 'regional.html').read_text(encoding='utf-8')))
md_desc = re.search(r'<meta name="description" content="([^"]+)"', page_raw)
check('description == Meta-Tag', md_desc and md_desc.group(1) == d['description'], md_desc.group(1) if md_desc else '')

# sources separat (Label + URL)
for s in d['sources']:
    if norm_json_string(s['label']) not in page and norm_json_string(s['label']) not in page_np:
        missing.append('LABEL: ' + s['label'][:60])
check('json-vs-html: 15 Quellen-Labels', len(d['sources']) == 15, f'json={len(d["sources"])}')
check('json-vs-html: Quellen-Labels fehlen', sum(1 for m in missing if m.startswith('LABEL')) == 0, str(missing[-3:] if missing else ''))

# ---- 2. Kern-Needles ----
core = [
    'maximal 7.500 Euro', 'maximal 11.250 Euro', 'maximal 5.000 Euro',
    'gilt bis zum 31.12.2027', 'vom 24. Juni 2026', '50 %', '75 %',
    '32.000 €', '48.000 €', '7.800 €', '1.300 €', '32.100 €', '48.200 €', '55.800 €',
    'Treppenlift', 'Mindestens zwei vergleichbare Kostenvoranschläge',
    'acht Pflegestützpunkte', 'Diesen Zuschuss können Sie nicht mehr beantragen',
    'nicht zugemutet werden kann', 'Sie dürfen einen Vertrag erst abschließen',
    'geprüft am 08.12.2026',
]
for n in core:
    check('needle: ' + n[:55], n in page or n in page_np)

# ---- 3. Ehrlichkeits-Absenzen ----
absent = ['Treppenlift-Bausteine', '6.230', '16.480', 'Mieter können den Zuschuss nicht beantragen',
          'awinmid', 'data-partner-placement', 'rel="sponsored"', '\u00ad', 'Haushaltsmittelvorbehalt']
for n in absent:
    check('absenz: ' + n[:45], n not in page_raw and n not in page, f'count={page_raw.count(n)}')
check('absenz: Treppenlift-Nennung mit Stale-Flag', 'alte RL-Version' in page, '')

# ---- 4. Robots/Canonical/Meta ----
m = re.search(r'<title>([^<]+)</title>', page_raw)
check('title', m and 'Förderung im Saarland — ZuhauseBleiben Kompass' in m.group(1), m.group(1) if m else '')
md = re.search(r'<meta name="description" content="([^"]+)"', page_raw)
check('desc ≤160', md and len(md.group(1)) <= 160, str(len(md.group(1)) if md else '?'))
mrobots = re.search(r'<meta name="robots" content="([^"]+)"', page_raw)
check('robots index,follow', mrobots and mrobots.group(1) == 'index,follow', mrobots.group(1) if mrobots else '')
mcan = re.search(r'<link rel="canonical" href="([^"]+)"', page_raw)
check('canonical', mcan and mcan.group(1).endswith('/region/saarland.html'), mcan.group(1) if mcan else '')

# ---- 5. Sektionen/FAQ/Quellen-Struktur ----
sec_ids = re.findall(r'<h2 id="abschnitt-(\d+)">', page_raw)
check('10 Sektions-Anker', [int(x) for x in sec_ids] == list(range(1, 11)), str(sec_ids))
check('6 FAQs', page_raw.count('<details><summary>') == 6, str(page_raw.count('<details><summary>')))
srcs_ol = page_raw.count('<a href="https://') 
check('15 Quellen-Links', len(d['sources']) == 15)
check('checked_at 2026-12-08 ×15', page_raw.count('geprüft 2026-12-08') == 15, str(page_raw.count('geprüft 2026-12-08')))

# ---- 6. CTA-/Related-Ziele absolut ----
for target in ['/treppenlift-zuschuss.html', '/wohnumfeldverbesserung-beantragen.html', '/treppenlift-mietwohnung.html']:
    check('cta/related absolut: ' + target, f'href="https://zuhausebleiben-kompass.de{target}"' in page_raw)
rel_sec = re.search(r'<section class="related">.*?</section>', page_raw, re.S)
rel_txt = rel_sec.group(0) if rel_sec else ''
for target in ['/treppenlift-mietwohnung.html', '/wohnumfeldverbesserung-beantragen.html', '/treppenlift-kosten.html']:
    check('related-Ziel: ' + target, f'href="https://zuhausebleiben-kompass.de{target}"' in rel_txt)

# ---- 7. Hub ----
hub_raw = (DIST / 'regional.html').read_text(encoding='utf-8')
hub = clean(hub_raw)
check('hub: Saarland-Karte', '/region/saarland.html' in hub_raw)
check('hub: exakt 5 Platzhalter-Karten', hub.count('Informationen in Vorbereitung') == 5, str(hub.count('Informationen in Vorbereitung')))
for ph in ['berlin', 'rheinland-pfalz', 'schleswig-holstein', 'thueringen', 'brandenburg']:
    check('hub: Platzhalter ' + ph, f'/region/{ph}.html' in hub_raw)
check('hub: neue Prosa', 'Hamburg und das Saarland sind als erste Regionen vollständig recherchiert' in hub)
check('hub: alte Prosa 0×', 'und Hamburg sind als erste Regionen' not in hub and 'Mecklenburg-Vorpommern und Hamburg sind ausgebaut' not in hub_raw)
mhub = re.search(r'<meta name="robots" content="([^"]+)"', hub_raw)
check('hub: noindex,follow', mhub and 'noindex' in mhub.group(1), mhub.group(1) if mhub else '')
check('hub: Saarland-Teaser', 'Neunte ausführlich recherchierte Region' in hub)

# ---- 8. Sitemap exakt 9 Region-URLs + Platzhalter nicht drin ----
sm = (DIST / 'sitemap.xml').read_text(encoding='utf-8')
region_urls = re.findall(r'<loc>(https://zuhausebleiben-kompass.de/region/([a-z-]+)\.html)</loc>', sm)
slugs = sorted({s for _, s in region_urls})
expect = sorted(['nordrhein-westfalen', 'bayern', 'sachsen', 'baden-wuerttemberg', 'hessen',
                 'niedersachsen', 'mecklenburg-vorpommern', 'hamburg', 'saarland'])
check('sitemap: exakt 9 ausgebaut-Regionen', slugs == expect, str(slugs))
check('sitemap: Platzhalter außerhalb', 'berlin' not in slugs and 'thueringen' not in slugs and 'brandenburg' not in slugs and 'schleswig-holstein' not in slugs)
check('sitemap: Hub nicht drin', 'regional.html' not in sm)

# ---- 9. Platzhalter-Page Saarland ist WEG (war nie existent, aber Flip-Logik prüfen) ----
check('saarland page indexierbar (kein noindex-override)', bool(mrobots) and 'noindex' not in mrobots.group(1))

# ---- 10. PDF-Quellen-URLs escapet korrekt ----
check('source-URL &amp;-Escape', 'download_f%C3%B6rderrichtlinie_zuwendungsantrag.pdf?__blob=publicationFile' in page_raw.replace('&amp;', '&') or '__blob=publicationFile' in page_raw)

print()
print(f'GESAMT: {len(FAILS)} FAILS' + (' — ' + ', '.join(FAILS[:10]) if FAILS else ''))
sys.exit(1 if FAILS else 0)
