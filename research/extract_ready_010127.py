import re, html, pathlib, urllib.request, json

RAW = pathlib.Path('research/evidence/0101-ready-to-fire-010127/raw')
UA = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'}

def clean(b, iso=False):
    t = b.decode('iso-8859-1','replace') if iso else b.decode('utf-8','replace')
    t = html.unescape(t); t = t.replace('\u00ad','')
    t = re.sub(r'<script[^>]*>.*?</script>',' ',t,flags=re.S); t = re.sub(r'<style[^>]*>.*?</style>',' ',t,flags=re.S)
    t = re.sub(r'<[^>]+>',' ',t)
    return re.sub(r'\s+',' ',t)

# 1. SGB XI Header-Standzeile
t = clean((RAW/'gii_sgb11_gesamtausgabe_010127.html').read_bytes(), iso=True)
m = re.search(r'(Zuletzt geändert[^)]{0,180}?)\)', t)
print('SGB11-HEADER:', (m.group(0) if m else 'KEIN Stand-Header')[:220])
m2 = re.search(r'Nr\. 433|Nr\. 438|Nr\. 383', t)
print('SGB11-HINT:', m2.group(0) if m2 else 'none')

# 2. §§ 39/39b/45b Volltexte (Neufassung) + §42a-Status
for sec in ('39','39b','45b'):
    t = clean((RAW/f'gii_sgb11_{sec}_010127.html').read_bytes(), iso=True)
    m = re.search(r'§ {0,3}\d+[a-z]?.{200,}', t)
    body = t[t.find('Einzelnorm'):]
    body = body.split('Fußnoten')[0] if 'Fußnoten' in body else body
    (RAW/f'gii_sgb11_{sec}_clean_010127.txt').write_text(t, encoding='utf-8')
    core = re.sub(r'^.*?(Einzelnorm|§ )', '', t)[:1] if False else t
    i = t.find('(1)')
    seg = t[i:i+1500] if i>=0 else t[:1500]
    print(f'--- §{sec} ({len(t)} chars) ---')
    print(seg[:1200])

# 3. §42a-Status (erwartet: weg)
try:
    req = urllib.request.Request('https://www.gesetze-im-internet.de/sgb_11/__42a.html', headers=UA)
    b = urllib.request.urlopen(req, timeout=30).read()
    print('§42a: 200 —', clean(b, iso=True)[:200])
except Exception as e:
    print('§42a:', type(e).__name__, getattr(e,'code',''))

# 4. §61-Satz SGB V voll
t = clean((RAW/'gii_sgb5_61_010127.html').read_bytes(), iso=True)
m = re.search(r'Zuzahlungen, die Versicherte.{0,320}', t)
print('--- §61 SGB V ---')
print(m.group(0)[:420] if m else t[:420])
(RAW/'gii_sgb5_61_clean_010127.txt').write_text(t, encoding='utf-8')

# 5. Flip-Ziel-Sätze in den 4 PNOG-Artikeln
print('=== PNOG-FLIP-ZIELE ===')
pats = ['sobald das Gesetz in Kraft getreten ist','Ab dem 1. Januar 2027 ersetzt','tritt am 1. Januar 2027 in Kraft','Die Struktur tritt am 1. Januar 2027','Was sich zum 1. Januar 2027 ändert','treten zum 1. Januar 2027 in Kraft','Bis zum 31. Dezember 2026 beträgt er bis zu 131']
for slug in ['treppenlift-foerderung-ohne-pflegegrad','ueberbrueckungsbetrag-pflegekasse','verhinderungspflege-tagespflege-ueberblick','hausnotruf-uebernahme-pflegekasse']:
    j = json.loads(pathlib.Path(f'content-ready/{slug}.json').read_text(encoding='utf-8'))
    s = json.dumps(j, ensure_ascii=False)
    print(f'-- {slug} --')
    for p in pats:
        for m in re.finditer(re.escape(p), s):
            i = m.start()
            print(f'  [{p[:40]}…] …{s[max(0,i-160):i+240]}…')
    srcs = j.get('sources') or j.get('quellen') or []
    print('  SOURCES:', [(x.get('id'), (x.get('title') or '')[:40], (x.get('checked_at') or '')[:10]) for x in srcs][:16])

# 6. §61-Klasse: aktuelle §61-Stellen je Datei
print('=== §61-KLASSE ===')
p61 = ['mindestens jedoch 5 Euro','höhst','höchstens 10 Euro','7,50','ab 2027','Ab dem 1. Januar 2027']
for slug in ['hilfsmittel-dusch-wc-uebernahme','wc-hoeher-setzen','rollator-versicherung-haftpflicht','rollator-auswahl-passform-kosten','hilfsmittel-pflegekasse-uebernahme','hausnotruf-schluesselhinterlegung','treppenlift-foerderung-ohne-pflegegrad']:
    s = pathlib.Path(f'content-ready/{slug}.json').read_text(encoding='utf-8')
    print(f'-- {slug} --')
    for p in ['mindestens jedoch 5 Euro','höchstens 10 Euro','7,50','ab 2027','(ab 2027']:
        for m in re.finditer(re.escape(p), s):
            i = m.start()
            print(f'  [{p}] …{s[max(0,i-130):i+180]}…')

# 7. MV-Region: Prüfstand/Geltungsende-Sätze
print('=== MV-RL-REGION ===')
s = pathlib.Path('data/region-mecklenburg-vorpommern.json').read_text(encoding='utf-8')
for p in ['außer Kraft','Geltungsende','31. Dezember 2026','Prüfstand','geprüft am','checked_at','Abruf']:
    for m in list(re.finditer(re.escape(p), s))[:3]:
        i = m.start()
        print(f'  [{p}] …{s[max(0,i-140):i+170]}…')
