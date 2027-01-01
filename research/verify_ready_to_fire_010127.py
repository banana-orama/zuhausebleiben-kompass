"""Verify-Gate Ready-to-Fire 01.01.2027 — prüft LAUNCH-dist gegen die Flip-Needs."""
import pathlib, re, sys, json

DIST = pathlib.Path('dist')
FAILS = []; PASSES = [0]

def need(page, needle, ctx=''):
    p = DIST/page
    if not p.exists(): FAILS.append(f'{page} EXISTS'); return
    s = p.read_text(encoding='utf-8')
    s = re.sub(r'<[^>]+>', ' ', s)
    if needle in s: PASSES[0] += 1
    else: FAILS.append(f'{page} NEEDLE fehlt: {needle[:70]} {ctx}')

def absent(page, needle):
    p = DIST/page
    if not p.exists(): FAILS.append(f'{page} EXISTS'); return
    s = p.read_text(encoding='utf-8')
    if needle not in s: PASSES[0] += 1
    else: FAILS.append(f'{page} ALT-FORM noch live: {needle[:70]}')

def robots(page, want):
    p = DIST/page
    if not p.exists(): FAILS.append(f'{page} EXISTS'); return
    s = p.read_text(encoding='utf-8')
    m = re.search(r'<meta name="robots" content="([^"]+)"', s)
    if m and m.group(1) == want: PASSES[0] += 1
    else: FAILS.append(f'{page} robots={m.group(1) if m else "none"} want={want}')

def src_checked(page, urlfrag, date):
    p = DIST/page
    if not p.exists(): FAILS.append(f'{page} EXISTS'); return
    s = p.read_text(encoding='utf-8')
    # Quelle-Block: checked_at nahe der URL
    i = s.find(urlfrag)
    if i < 0: FAILS.append(f'{page} source-url fehlt: {urlfrag[:50]}'); return
    win = s[max(0,i-700):i+700]
    if date in win: PASSES[0] += 1
    else: FAILS.append(f'{page} checked_at {date} nicht neben {urlfrag[:40]}')

# --- PNOG-Flip (3 Artikel) ---
ub = 'ueberbrueckungsbetrag-pflegekasse.html'
need(ub, 'Seit dem 1. Januar 2027 ersetzt der Überbrückungsbetrag')
need(ub, 'am 30. Dezember 2026 im BGBl. 2026 I Nr. 438 verkündet')
need(ub, 'Der Überbrückungsbetrag ist zum 1. Januar 2027 in Kraft getreten (BGBl. 2026 I Nr. 438)')
need(ub, 'Die Struktur ist am 1. Januar 2027 in Kraft getreten (verkündet im BGBl. 2026 I Nr. 438 vom 30. Dezember 2026)')
absent(ub, 'Ab dem 1. Januar 2027 ersetzt')
absent(ub, 'stand bei unserer Prüfung am 22. Dezember 2026 noch aus')
absent(ub, 'Die Struktur tritt am 1. Januar 2027 in Kraft;')
absent(ub, 'Heute gilt der Gemeinsame Jahresbetrag')
need(ub, 'Bis zum 31. Dezember 2026 galt der Gemeinsame Jahresbetrag')
need(ub, 'BGBl. 2026 I Nr. 438 vom 30.12.2026 – Pflegeneuordnungsgesetz')
src_checked(ub, 'recht.bund.de/bgbl/1/2026/438/regelungstext.pdf', '2026-12-31')
robots(ub, 'index,follow')

vp = 'verhinderungspflege-tagespflege-ueberblick.html'
need(vp, 'Was sich zum 1. Januar 2027 geändert hat')
absent(vp, 'Was sich zum 1. Januar 2027 ändert')
need(vp, 'die wesentlichen Änderungen sind zum 1. Januar 2027 in Kraft getreten.')
need(vp, 'Seit dem 1. Januar 2027 entfällt der Gemeinsame Jahresbetrag')
need(vp, 'Seit dem 1. Januar 2027 ist der Entlastungsbetrag auf bis zu 393 Euro je Kalendervierteljahr')
absent(vp, 'Änderungen treten zum 1. Januar 2027 in Kraft')
absent(vp, 'Ab 1. Januar 2027 wird der Entlastungsbetrag')
robots(vp, 'index,follow')

hn = 'hausnotruf-uebernahme-pflegekasse.html'
need(hn, 'Bis zum 31. Dezember 2026 betrug er bis zu 131 Euro monatlich und stand')
need(hn, 'seit dem 1. Januar 2027 richtet sich der Entlastungsbetrag (bis zu 393 Euro je Kalendervierteljahr) nur an Pflegegrade 2 bis 5')
absent(hn, 'beträgt er bis zu 131 Euro monatlich und steht')
absent(hn, 'weder in der geltenden noch in der künftigen Fassung')
need(hn, 'weder in der alten noch in der neuen Fassung')
robots(hn, 'index,follow')

fp = 'treppenlift-foerderung-ohne-pflegegrad.html'
need(fp, 'konkret geändert haben, beschreiben die pflegebezogenen Ratgeber zum Überbrückungsbetrag')
absent(fp, 'sobald das Gesetz in Kraft getreten ist')

# --- §61-Klasse (5 Artikel) ---
for page, spot in [
  ('hilfsmittel-dusch-wc-uebernahme.html','seit dem 1. Januar 2027 mindestens 7,50, höchstens 15 Euro'),
  ('wc-hoeher-setzen.html','seit dem 1. Januar 2027 mindestens 7,50 Euro, höchstens 15 Euro'),
  ('wc-hoeher-setzen.html','Nach § 61 Satz 1 SGB V (Neufassung seit dem 1. Januar 2027)'),
  ('rollator-versicherung-haftpflicht.html','„mindestens jedoch 7,50 Euro und höchstens 15 Euro“'),
  ('rollator-versicherung-haftpflicht.html','Seit dem 1. Januar 2027 gilt das: Das GKV-Beitragssatzstabilisierungsgesetz'),
  ('rollator-auswahl-passform-kosten.html','seit dem 1. Januar 2027 mindestens 7,50 Euro und höchstens 15 Euro'),
  ('hilfsmittel-pflegekasse-uebernahme.html','seit dem 1. Januar 2027 mindestens 7,50 und höchstens 15 Euro (Neufassung des § 61 SGB V'),
]:
    need(page, spot)
src_checked('rollator-versicherung-haftpflicht.html', 'sgb_5/__61.html', '2027-01-01')
src_checked('wc-hoeher-setzen.html', 'sgb_5/__61.html', '2027-01-01')
src_checked('hilfsmittel-dusch-wc-uebernahme.html', 'sgb_5/__61.html', '2027-01-01')
src_checked('rollator-auswahl-passform-kosten.html', 'sgb_5/__61.html', '2027-01-01')
src_checked('hilfsmittel-pflegekasse-uebernahme.html', 'sgb_5/__61.html', '2027-01-01')
# Alt-§61-Present-Formen sitewide 0x
for page in ['hilfsmittel-dusch-wc-uebernahme.html','wc-hoeher-setzen.html','rollator-versicherung-haftpflicht.html','rollator-auswahl-passform-kosten.html','hilfsmittel-pflegekasse-uebernahme.html']:
    absent(page, 'mindestens 5, höchstens 10 Euro an der Abgabestelle')
    absent(page, 'mindestens 5 Euro und höchstens 10 Euro, jeweils nicht mehr')
    absent(page, 'Ab dem 1. Januar 2027: mindestens 7,50')
    absent(page, 'Ab dem 1. Januar 2027 gelten mindestens 7,50')
    absent(page, 'dann mindestens 7,50 und höchstens 15 Euro')
    absent(page, 'Ab dem 1. Januar 2027 gilt die Neufassung')

# --- KfW-Sweep (10 Regionen + Hinweis) ---
A_NEW_FRAGMENT = 'Die Wiederöffnung ist bestätigt: „Antragstellung ist auch in 2027 wieder möglich“'
FAQ_NEW_FRAGMENT = 'Die Wiederöffnung für 2027 ist bestätigt („Antragstellung ist auch in 2027 wieder möglich“), der Förderstart erfolgt aber „erst im Verlauf des Jahres 2027“'
D_NEW_FRAGMENT = '2026 ausgeschöpft ist (Wiederöffnung 2027 bestätigt, Förderstart im Jahresverlauf)'
regions = ['baden-wuerttemberg','bayern','brandenburg','hamburg','hessen','mecklenburg-vorpommern','niedersachsen','nrw','saarland','sachsen']
SLUG = {'nrw':'nordrhein-westfalen'}
def rpage(r): return f'region/{SLUG.get(r,r)}.html'
for r in regions:
    page = rpage(r)
    need(page, 'erst im Verlauf des Jahres 2027')
    absent(page, 'Sollten im Jahr 2027 erneut Bundesmittel')
    absent(page, 'nicht zugesagt')
    if r != 'brandenburg':
        src_checked(page, 'Altersgerecht-Umbauen-Investitionszuschuss', '2027-01-01')
for r in ['baden-wuerttemberg','bayern','hamburg','hessen','mecklenburg-vorpommern','niedersachsen','nrw','saarland','sachsen']:
    need(rpage(r), D_NEW_FRAGMENT)
for r in ['baden-wuerttemberg','brandenburg','hamburg','hessen','mecklenburg-vorpommern','niedersachsen','saarland']:
    need(rpage(r), A_NEW_FRAGMENT)
for r in ['bayern','nrw','sachsen']:
    need(rpage(r), FAQ_NEW_FRAGMENT)
need('region/sachsen.html', 'Wiederöffnung 2027 bestätigt (Stand 01.01.2027)') if False else None
need('region/sachsen.html', 'Zuschuss gestoppt, Wiederöffnung 2027 bestätigt')
absent('region/sachsen.html', 'Wegen der hohen Nachfrage')
absent('region/sachsen.html', 'Laufende Anträge sind nicht betroffen')
need('region/sachsen.html', 'Antragsstopp-Wortlaut')

# --- MV-RL (region page) ---
mv = 'region/mecklenburg-vorpommern.html'
need(mv, 'das am 31. Dezember 2026 geendet hat; eine Verlängerung oder Nachfolge war bei unserem Direktabruf am 1. Januar 2027')
need(mv, 'war zum Direktabruf am 1. Januar 2027 nicht dokumentiert; die Richtlinie ist mit Ablauf des 31. Dezember 2026 außer Kraft')
need(mv, 'Geltung 01.01.–31.12.2026 (mit Ablauf des 31.12.2026 außer Kraft); Direktabruf 1. Januar 2027')
_t = re.sub(r'<[^>]+>', ' ', (DIST/mv).read_text(encoding='utf-8')) if (DIST/mv).exists() else ''
if _t.count('via Internet-Archive-Snapshot') == 1: PASSES[0] += 1
else: FAILS.append('MV Archive-Snapshot-Rest: '+str(_t.count('via Internet-Archive-Snapshot'))+' (erwartet 1 = Merkblatt-Label)')
absent(mv, 'automatisierte Abrufe blockiert')
src_checked(mv, 'lesefassung-richtlinie-inkl-aenderungserlasse.pdf', '2027-01-01')

# --- llms-full + RSS + sitemap + robots.txt ---
lf = DIST/'llms-full.txt'
if lf.exists():
    t = lf.read_text(encoding='utf-8')
    for n in ['Seit dem 1. Januar 2027 ersetzt der Überbrückungsbetrag','konkret geändert haben, beschreiben die pflegebezogenen Ratgeber zum Überbrückungsbetrag']:
        if n in t: PASSES[0] += 1
        else: FAILS.append(f'llms-full NEEDLE fehlt: {n[:60]}')
else: FAILS.append('llms-full.txt EXISTS')
sm = (DIST/'sitemap.xml').read_text(encoding='utf-8')
locs = sm.count('<loc>')
if locs == 72: PASSES[0] += 1
else: FAILS.append(f'sitemap locs={locs} != 72 (keine neue Seite erwartet)')
print(f'SITEMAP-LOCS: {locs}')
for f in ['ueberbrueckungsbetrag-pflegekasse.html','verhinderungspflege-tagespflege-ueberblick.html','hausnotruf-uebernahme-pflegekasse.html','region/sachsen.html','region/bayern.html','wc-hoeher-setzen.html']:
    if f'<loc>https://zuhausebleiben-kompass.de/{f}</loc>' not in sm: FAILS.append(f'sitemap fehlt: {f}')

print(f'\n=== GATE-RESULT: {PASSES[0]} PASS / {len(FAILS)} FAIL ===')
for f in FAILS: print('FAIL:', f)
sys.exit(1 if FAILS else 0)
