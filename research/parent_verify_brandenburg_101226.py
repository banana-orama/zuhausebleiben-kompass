#!/usr/bin/env python3
# Parent-Live-Verify Region Brandenburg (10.12.2026)
# Re-verifiziert die Screen-Kernbelege (Screen vom 08.12.2026) frisch gegen die Live-Originale.
# Traps: gii ISO-8859-1+Entities; KfW &shy;-Entity (unescape vor U+00AD-Strip); Bravors Amts-Leerzeichen
# in Beträgen ("12 000") → Whitespace-Normalisierung; Zeilenumbruch-Brüche in RL-HTML → \s+-Collapse;
# ILB = Nuxt-SPA (curl liefert Shell) → Live-Fetch dokumentiert, Needles primär auf Screen-Evidenz,
# ILB-RL-PDF als direkter PDF-Fetch probiert.
import sys, re, json, subprocess, urllib.request, html
from pathlib import Path

EV = Path('research/evidence/region-brandenburg-101226/parent_recheck')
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
    s = html.unescape(s)          # Entity-Traps zuerst (&shy;, &nbsp;, ä)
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
    s = s.replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2009', ' ')
    return re.sub(r'\s+', ' ', s)

LEDGER = 'research/region-screen-081226-brandenburg-ledger.json'
led = json.load(open(LEDGER))
srcs = led['sources'] if isinstance(led, dict) else led
URL = {i + 1: s['url'] for i, s in enumerate(srcs)}
print('Ledger-Quellen:', len(srcs))

# ---- 1. Bravors RL 2026 (amtliche Lesefassung, führende Rechtsquelle) ----
try:
    raw, cs = fetch(URL[1], 'bravors_wohnraumanpassungsr_live.html')
    t = norm_ws(clean_html(raw, cs))
    check('bravors: Zuschuss 12 000/14 000 (Nr. 5.4)',
          'Der Zuschuss beträgt bis zu 12 000 Euro je Wohnung für Maßnahmen nach Nummer 2.1, 14 000 Euro je Wohnung für Maßnahmen nach Nummer 2.2.' in t)
    check('bravors: Einzelfall-Klausel (Nr. 2.2)',
          'Über das geeignete höhenüberwindende Hilfsmittel entscheidet der Einzelfall.' in t)
    check('bravors: Eigenanteil 10 Prozent (Nr. 4.1)',
          'Eigenleistung soll mindestens 10 Prozent der Gesamtausgaben betragen.' in t)
    check('bravors: Mieter antragsberechtigt (Nr. 3.1)', 'Mieterin oder Mieter von Mietwohnungen' in t)
    check('bravors: Geltungsdauer 2026–2028 (Nr. 9)',
          'Diese Richtlinie tritt mit Wirkung vom 1. Januar 2026 in Kraft.' in t and
          'Sie tritt mit Ablauf des 31. Dezember 2028 außer Kraft.' in t)
    tl = t.count('Treppenlift') + t.count('Treppensitzlift')
    check('bravors: Treppenlift/Treppensitzlift 0x in RL 2026', tl == 0, f'count={tl}')
    check('bravors: GdB 80 (Nr. 4.2)', 'mindestens 80' in t)
    check('bravors: Kombination (Nr. 5.5)', 'Altersgerecht Umbauen' in t)
except Exception as e:
    check('bravors fetch', False, repr(e)[:140])

# ---- 2. ILB-RL-PDF (direkter Fetch; SPA-HTML separat als Evidenz-Check) ----
try:
    data, _ = fetch(URL[3], 'ilb_richtlinie_live.pdf')
    t = norm_ws(pdf_text(data, 'ilb_richtlinie_live.pdf'))
    check('ilb-rl-pdf: 12 000/14 000 Euro je Wohnung',
          ('12 000 Euro je Wohnung' in t or '12.000 Euro je Wohnung' in t) and
          ('14 000 Euro je Wohnung' in t or '14.000 Euro je Wohnung' in t))
    tl = t.count('Treppenlift')
    check('ilb-rl-pdf: Treppenlift 0x', tl == 0, f'count={tl}')
except Exception as e:
    check('ilb-rl-pdf fetch (spa-falle: fallback auf screen-evidenz)', False, repr(e)[:140])
    try:
        t = norm_ws(Path('research/evidence/region-screen-081226/brandenburg/ilb-richtlinie-15233.txt').read_text())
        check('ilb-rl-pdf(screen-081226): 12 000/14 000', '12 000' in t and '14 000' in t)
        check('ilb-rl-pdf(screen-081226): Treppenlift 0x', t.count('Treppenlift') == 0)
    except Exception as e2:
        check('ilb-rl-pdf evidence', False, repr(e2)[:120])

# ---- 3. ILB-Produktseite + Kurzinformation + Antragsformular: Screen-Evidenz (SPA) ----
try:
    t = norm_ws(Path('research/evidence/region-screen-081226/brandenburg/ilb-programmseite-rendered.txt').read_text())
    check('ilb-produktseite(screen-081226): gültig bis 31.12.2028', '31. Dezember 2028' in t or '31.12.2028' in t)
    check('ilb-produktseite(screen-081226): Treppenlift 0x', t.count('Treppenlift') == 0)
except Exception as e:
    check('ilb evidence', False, repr(e)[:120])
try:
    data, _ = fetch(URL[5], 'ilb_antrag_live.pdf')
    t = norm_ws(pdf_text(data, 'ilb_antrag_live.pdf'))
    check('ilb-antrag-pdf(live): Treppenlift 0x', t.count('Treppenlift') == 0, f'count={t.count("Treppenlift")}')
except Exception as e:
    check('ilb-antrag-pdf fetch', False, repr(e)[:140])

# ---- 4. FDB: abgelöste Fassung 12.02.2024 mit Treppensitzlift-AUSSCHLUSS (historischer Beleg) ----
try:
    raw, cs = fetch(URL[6], 'fdb_live.html')
    t = norm_ws(clean_html(raw, cs))
    check('fdb: Treppensitzlift-Ausschluss-Satz (Fassung 2024, als solche gekennzeichnet)',
          'Der Einbau von Treppensitzliften ist nicht förderfähig.' in t)
    check('fdb: Fassungs-Datierung 12.02.2024 sichtbar', '12.02.2024' in t or '12. Februar 2024' in t)
except Exception as e:
    check('fdb fetch', False, repr(e)[:140])

# ---- 5. KfW 455-B + 159 (Kontext-Regel: vor Build live gegenprüfen) ----
try:
    raw, cs = fetch('https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestandsimmobilie/F%C3%B6rderprodukte/Altersgerecht-Umbauen-Investitionszuschuss-(455)/', 'kfw_455b_live.html')
    t = norm_ws(clean_html(raw, cs))
    check('kfw-455b: Stopp-Wortlaut', 'Diesen Zuschuss können Sie nicht mehr beantragen.' in t)
    check('kfw-455b: 2027-Bedingung', '2027' in t)
except Exception as e:
    check('kfw-455b fetch', False, repr(e)[:140])
try:
    raw, cs = fetch('https://www.kfw.de/159', 'kfw_159_live.html')
    t = norm_ws(clean_html(raw, cs))
    check('kfw-159: bis zu 50.000 Euro je Wohneinheit', 'bis zu 50.000 Euro je Wohneinheit' in t)
    check('kfw-159: Treppenlifte im Maßnahmenkatalog', 'Treppenlifte' in t)
    check('kfw-159: Antrag vor Vertragsabschluss', 'Lieferungs- oder Leistungsverträgen' in t)
except Exception as e:
    check('kfw-159 fetch', False, repr(e)[:140])

# ---- 6. LASV EGH-Seite + Verfahrens-PDF ----
try:
    raw, cs = fetch(URL[9], 'lasv_egh_live.html')
    t = norm_ws(clean_html(raw, cs))
    check('lasv: Sozialamt-Landkreis-Verweis', 'zuständigen Sozialamtes in Ihrem Landkreis' in t or 'zuständigen Sozialamtes' in t)
except Exception as e:
    check('lasv-egh fetch', False, repr(e)[:140])
try:
    data, _ = fetch(URL[10], 'lasv_verfahren_live.pdf')
    t = norm_ws(pdf_text(data, 'lasv_verfahren_live.pdf'))
    check('lasv-verfahren-pdf: formlos möglich', 'formlos möglich' in t)
    check('lasv-verfahren-pdf: § 16 SGB I / § 108 SGB IX', ('§ 16 SGB I' in t and '§ 108 SGB IX' in t))
except Exception as e:
    check('lasv-verfahren-pdf fetch', False, repr(e)[:140])

# ---- 7. MASGZ Pflegestützpunkte ----
try:
    raw, cs = fetch(URL[11], 'masgz_psp_live.html')
    t = norm_ws(clean_html(raw, cs))
    check('masgz: trägerneutral und kostenlos', 'trägerneutral und kostenlos' in t)
    check('masgz: mindestens einen Pflegestützpunkt', 'mindestens einen Pflegestützpunkt' in t)
except Exception as e:
    check('masgz fetch', False, repr(e)[:140])

# ---- 8. gii §§ 113/77 SGB IX + § 554 BGB (ISO-8859-1-Trap) ----
for short, url, needles in [
    ('gii-113', 'https://www.gesetze-im-internet.de/sgb_9_2018/__113.html',
     ['Leistungen zur Sozialen Teilhabe']),
    ('gii-77', 'https://www.gesetze-im-internet.de/sgb_9_2018/__77.html',
     ['Leistungen für die Beschaffung, den Umbau, die Ausstattung und die Erhaltung von Wohnraum']),
    ('gii-554', 'https://www.gesetze-im-internet.de/bgb/__554.html',
     ['Barrierereduzierung']),
]:
    try:
        raw, cs = fetch(url, short + '_live.html')
        t = norm_ws(clean_html(raw, cs))
        for n in needles:
            check(short + ': ' + n[:50], n in t)
    except Exception as e:
        check(short + ' fetch', False, repr(e)[:140])

print()
print('GESAMT:', 'OK — 0 FAILS' if not FAILS else f'{len(FAILS)} FAILS: {FAILS}')
sys.exit(0 if not FAILS else 1)
