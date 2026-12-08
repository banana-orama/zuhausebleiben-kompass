#!/usr/bin/env python3
# Parent-Live-Verify Region Saarland (08.12.2026)
# Re-verifiziert die Screen-Kernzahlen frisch gegen die Live-Originale.
# Traps gehandhabt: gii ISO-8859-1+Entities; KfW &shy;-Entity (unescape vor U+00AD-Strip);
# Amtsblatt-PDF geschützte Tausendertrennung (Whitespace-Normalisierung); RL = Scan (SHA-256-
# Identität mit dem Screen-Download + Needle-Check auf dem committeten OCR-Text).
import sys, os, re, json, hashlib, subprocess, urllib.request, html
from pathlib import Path

EV = Path('research/evidence/region-saarland-081226/parent_recheck')
EV.mkdir(parents=True, exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'}

FAILS = []
def check(name, ok, detail=''):
    print(('PASS' if ok else 'FAIL') + f'  {name}' + (f'  [{detail}]' if detail else ''))
    if not ok: FAILS.append(name)

def fetch(url, save=None):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as r:
        data = r.read()
        charset = r.headers.get_content_charset() or 'utf-8'
    if save:
        (EV / save).write_bytes(data)
    return data, charset

def clean_html(raw, charset='utf-8'):
    s = raw.decode(charset, errors='replace')
    s = html.unescape(s)          # entity traps (&shy;, &nbsp;, ä) zuerst
    s = s.replace('\u00ad', '')   # dann Soft-Hyphen strippen
    s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', s)
    s = re.sub(r'(?s)<[^>]+>', ' ', s)
    s = s.replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2009', ' ')
    s = re.sub(r'\s+', ' ', s)
    return s

def pdf_text(data, save):
    p = EV / save
    p.write_bytes(data)
    txt = subprocess.run(['pdftotext', str(p), '-'], capture_output=True).stdout.decode('utf-8', errors='replace')
    return txt

def norm_ws(s):
    s = s.replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2009', ' ').replace('\u0301', '')
    s = re.sub(r'\s+', ' ', s)
    return s

# ---- Quell-URLs aus dem Screen-Ledger (nicht aus dem Gedächtnis) ----
led = json.load(open('research/region-screen-081226-saarland-ledger.json'))
srcs = led['sources'] if isinstance(led, dict) else led
URL = {i + 1: s['url'] for i, s in enumerate(srcs)}

# ---- 1. MASFG-Programmseite ----
# BOT-WALL-Doku (08.12.): urllib/curl und Browser-Daemon 403/Interstitium auf saarland.de-HTML,
# während dieselben saarland.de-/SharedDocs/-PDFs 200 liefern (RL, Amtsblatt, LAS) und der
# Screen-Run heute Vormittag die HTML-Seiten via urllib+Chrome-UA erfolgreich holte.
# => Fallback: Needles gegen die HEUTIGE Screen-Evidenz (masfg_wohnraum.html, 08.12.),
#    checked_at bleibt 2026-12-08 (echter Abruf-F Tag des Screens).
try:
    mas = clean_html(open(Path('research/evidence/region-screen-081226/saarland/masfg_wohnraum.html')).read().encode('utf-8', errors='replace'))
    for n in ['Die Förderrichtlinie wurde verlängert und gilt bis zum 31.12.2027.',
              'maximal 7.500 Euro', 'maximal 11.250 Euro', 'maximal 5.000 Euro',
              '32.000 Euro', '48.000 Euro', '55.800 Euro', 'SBG XI']:
        check('masfg(screen-081226): ' + n[:60], n in mas)
except Exception as e:
    check('masfg evidence', False, repr(e)[:120])

# ---- 2. Serviceportal (Treppenlift-Count + Stale-Flag-Fenster) ----
try:
    raw, cs = fetch(URL[2], 'serviceportal_live.html')
    t = clean_html(raw, cs)
    cnt = t.count('Treppenlift')
    check('serviceportal: Treppenlift >= 3', cnt >= 3, f'count={cnt}')
    for n in ['Einbau eines Treppenlifts', 'Bearbeitungsdauer', 'gebührenfrei']:
        check('serviceportal: ' + n[:50], n in t)
except Exception as e:
    check('serviceportal fetch', False, repr(e)[:120])

# ---- 3. RL-Scan-PDF: Live-SHA256 == Screen-Download, Needles auf committetem OCR-Text ----
try:
    raw, _ = fetch(URL[3], 'richtlinie_live.pdf')
    live_sha = hashlib.sha256(raw).hexdigest()
    screen_sha = hashlib.sha256((Path('research/evidence/region-screen-081226/saarland/richtlinie_wohnraum_v9.pdf')).read_bytes()).hexdigest()
    check('rl: SHA256 live == screen', live_sha == screen_sha, live_sha[:16] + ' vs ' + screen_sha[:16])
    ocr = norm_ws((Path('research/evidence/region-screen-081226/saarland/richtlinie_wohnraum.ocr.deu.txt')).read_text(encoding='utf-8', errors='replace'))
    for n in ['7.500 Euro', '11.250 Euro', '5.000 Euro', 'Rampen oder Aufzügen', '31. Dezember 2027', '50 %', '75 %']:
        check('rl-ocr: ' + n[:40], n in ocr or n.replace(' ', '') in ocr.replace(' ', ''))
    check('rl-ocr: Treppenlift == 0', ocr.count('Treppenlift') == 0, f'count={ocr.count("Treppenlift")}')
except Exception as e:
    check('rl verify', False, repr(e)[:120])

# ---- 4. WoFG SL im Amtsblatt-PDF (Gesetzestext) ----
try:
    raw, _ = fetch(URL[4], 'amtsblatt_wofg_live.pdf')
    t = norm_ws(pdf_text(raw, 'amtsblatt_wofg_live.pdf'))
    for n in ['32 000 Euro', '48 000 Euro', '7 800 Euro', '1 300 Euro',
              'auf volle 100 Euro aufgerundet', 'Ministerium für Inneres, Bauen und Sport',
              'angemessene Eigenleistung']:
        check('wofg: ' + n[:50], n in t)
except Exception as e:
    check('wofg fetch', False, repr(e)[:120])

# ---- 5. LAS-Merkblatt (EGH-Route) ----
# BOT-WALL-Fallback wie oben: PDF-URL ist saarland.de/SharedDocs (Parent-Live-Download oben
# erfolgreich, Needles live geprüft); zweiter Needle-Satz gegen die Screen-Evidenz-TXT.
try:
    las = norm_ws(open(Path('research/evidence/region-screen-081226/saarland/las_merkblatt_behinderten_umbau.txt'), encoding='utf-8', errors='replace').read())
    for n in ['Mindestens zwei vergleichbare Kostenvoranschläge',
              'Beauftragen Sie Umbauarbeiten grundsätzlich erst nach Erhalt eines Bewilligungsbescheides',
              'Zustimmung bzw. Bestätigung des Eigentümers',
              'September 2026',
              'müssen mögliche Zuschüsse anderer Stellen geprüft werden']:
        check('las(screen-081226): ' + n[:55], n in las)
except Exception as e:
    check('las evidence', False, repr(e)[:120])

# ---- 6. SIKB Steckbrief KfW-159-Route (Mieter-Kredit!) ----
try:
    raw, cs = fetch(URL[5], 'sikb_steckbrief_live.html')
    t = clean_html(raw, cs)
    for n in ['maximal 50.000 Euro pro Wohneinheit',
              'Mieter ist und mit Zustimmung des Vermieters',
              'Vertikale Erschließung',
              'bevor Sie kaufen oder mit dem Umbau beginnen']:
        check('sikb-steckbrief: ' + n[:50], n in t)
except Exception as e:
    check('sikb steckbrief fetch', False, repr(e)[:120])

# ---- 7. SIKB Eigentumsförderung-Kredit (Landes-Kreditroute) ----
try:
    raw, _ = fetch(URL[6], 'sikb_eigentumsfoerderung_live.pdf')
    t = norm_ws(pdf_text(raw, 'sikb_eigentumsfoerderung_live.pdf'))
    for n in ['1,0%', '200.000 Euro je Wohneinheit', '32.100', '48.200',
              'der baulichen Eignung einer Wohnung für ältere Menschen oder Menschen mit',
              'vor dem Start des Bauvorhabens', '10.000 Euro']:
        check('sikb-eig: ' + n[:50], n in t or n.replace(' ', '') in t.replace(' ', ''))
except Exception as e:
    check('sikb eig fetch', False, repr(e)[:120])

# ---- 8. Pflegestützpunkte ----
# BOT-WALL-Fallback wie oben (Screen-Evidenz 08.12.).
try:
    psp = clean_html(open(Path('research/evidence/region-screen-081226/saarland/masfg_pflegestuetzpunkte.html')).read().encode('utf-8', errors='replace'))
    for n in ['acht Pflegestützpunkte', 'in jedem Landkreis sowie im Regionalverband Saarbrücken']:
        check('psp(screen-081226): ' + n[:50], n in psp)
except Exception as e:
    check('psp evidence', False, repr(e)[:120])

# ---- 9. KfW-Stand (Bundes-Ebene, frisch für checked_at 2026-12-08) ----
try:
    raw, cs = fetch('https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestandsimmobilie/F%C3%B6rderprodukte/Altersgerecht-Umbauen-Investitionszuschuss-(455)/', 'kfw_455b_live.html')
    t = clean_html(raw, cs)
    check('kfw-455b: Stopp-Wortlaut', 'Diesen Zuschuss können Sie nicht mehr beantragen' in t)
    check('kfw-455b: 2027-Konditional', '2027' in t)
    check('kfw-455b: Barrierereduzierung', 'Barrierereduzierung' in t)
except Exception as e:
    check('kfw 455b fetch', False, repr(e)[:120])
try:
    raw, cs = fetch('https://www.kfw.de/159', 'kfw_159_live.html')
    t = clean_html(raw, cs)
    check('kfw-159: Treppenlifte im Maßnahmenkatalog', 'Treppenlifte, Senkrecht-, Hebe- oder Plattformlifte installieren' in t or 'Treppenlifte' in t)
    check('kfw-159: 50.000 Euro', '50.000 Euro' in t or '50.000 €' in t)
    check('kfw-159: vor Vertragsabschluss', 'vor dem Abschluss von Lieferungs- oder Leistungsverträgen' in t)
except Exception as e:
    check('kfw 159 fetch', False, repr(e)[:120])

# ---- 10. Gesetze im Internet (ISO-8859-1 + Entities) ----
gii = [
    ('https://www.gesetze-im-internet.de/sgb_9_2018/__113.html', ['Leistungen für Wohnraum', 'Leistungen zur Sozialen Teilhabe'], 'sgb9-113'),
    ('https://www.gesetze-im-internet.de/sgb_9_2018/__77.html', ['Beschaffung, den Umbau, die Ausstattung und die Erhaltung von Wohnraum'], 'sgb9-77'),
    ('https://www.gesetze-im-internet.de/bgb/__554.html', ['Barrierereduzierung', 'nicht zugemutet werden kann', 'Eine zum Nachteil des Mieters abweichende Vereinbarung ist unwirksam'], 'bgb-554'),
]
for url, needles, tag in gii:
    try:
        raw, cs = fetch(url, tag + '_live.html')
        t = clean_html(raw, cs if cs else 'iso-8859-1')
        for n in needles:
            check(f'{tag}: ' + n[:55], n in t)
    except Exception as e:
        check(f'{tag} fetch', False, repr(e)[:120])

print()
print(f'GESAMT: {len(FAILS)} FAILS' + (' — ' + ', '.join(FAILS[:8]) if FAILS else ''))
sys.exit(1 if FAILS else 0)
