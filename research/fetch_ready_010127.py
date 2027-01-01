import urllib.request, re, html, pathlib, hashlib, json

BASE = pathlib.Path('research/evidence/0101-ready-to-fire-010127')
RAW = BASE/'raw'; RAW.mkdir(parents=True, exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'}

def fetch(url, name):
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=45) as r:
            b = r.read()
    except Exception as e:
        print(f'FETCH-ERR {name}: {type(e).__name__} {e}')
        return None
    (RAW/name).write_bytes(b)
    print(f'FETCH {name}: {len(b)} bytes')
    return b

def clean(b, iso=False):
    t = b.decode('iso-8859-1', 'replace') if iso else b.decode('utf-8', 'replace')
    t = html.unescape(t)
    t = t.replace('\u00ad', '')
    t = re.sub(r'<script[^>]*>.*?</script>', ' ', t, flags=re.S)
    t = re.sub(r'<style[^>]*>.*?</style>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', t)

res = {}

# 1. gii SGB XI Gesamtausgabe header (PNOG-Nachreibe-Check)
b = fetch('https://www.gesetze-im-internet.de/sgb_11/BJNR101500994.html','gii_sgb11_gesamtausgabe_010127.html')
if b:
    t = clean(b, iso=True)
    hdr = ' '.join(t[:400].split())
    print('GII-SGB11-HEADER:', hdr[:260])
    res['gii_sgb11_header'] = hdr[:200]
    res['gii_neuordnung_count'] = t.count('Neuordnung der Pflegeversicherung')
    print('  Neuordnung count:', res['gii_neuordnung_count'])

# 2. gii §§ 39b / 39 / 45b (Nachreibe: 404 = gii noch nicht fertig)
for sec in ('39b','39','45b'):
    b = fetch(f'https://www.gesetze-im-internet.de/sgb_11/__{sec}.html', f'gii_sgb11_{sec}_010127.html')
    if b is None:
        res[f'gii_{sec}'] = 'ERR/404'
        continue
    t = clean(b, iso=True)
    res[f'gii_{sec}'] = {'ueberbrueckungsbetrag': t.count('Überbrückungsbetrag'), 'verhinderungspflege': t.count('Verhinderungspflege'), 'x131': t.count('131'), 'x125': t.count('125'), 'len': len(t)}
    print(f'GII §{sec}:', res[f'gii_{sec}'])

# 3. gii SGB V §61 — Flip-Check 7,50/15
b = fetch('https://www.gesetze-im-internet.de/sgb_5/__61.html','gii_sgb5_61_010127.html')
if b:
    t = clean(b, iso=True)
    res['gii_61'] = {'x750': t.count('7,50'), 'x15Euro': t.count('15 Euro'), 'x5Euro': t.count('5 Euro'), 'x10Euro': t.count('10 Euro')}
    print('GII §61:', res['gii_61'])
    m = re.search(r'betragen[^.]{0,200}\.', t)
    print('  §61 Satz:', (m.group(0) if m else t[:300])[:300])

# 4. BGBl 438 Regelungstext-PDF re-verify (md5) + ELI
b = fetch('https://recht.bund.de/bgbl/1/2026/438/regelungstext.pdf','bgbl438_regelungstext_010127.pdf')
if b:
    md5 = hashlib.md5(b).hexdigest()
    res['bgbl438_md5'] = md5
    print('BGBl438 md5:', md5, '(31.12: 98e2918ba964...)')
b = fetch('https://recht.bund.de/bgbl/1/2026/438','bgbl438_eli_010127.html')
if b:
    res['eli_len'] = len(b)
    print('ELI page bytes:', len(b))

# 5. KfW 455-B Produktseite (URL aus data-Dateien extrahieren)
urls = set()
for p in list(pathlib.Path('data').glob('*.json')) + list(pathlib.Path('content-ready').glob('*.json')):
    try:
        s = p.read_text(encoding='utf-8', errors='replace')
    except Exception:
        continue
    for m in re.finditer(r'https://www\.kfw\.de/[^"\'\s\\]*(?:455|Altersgerecht)[^"\'\s\\]*', s):
        urls.add(m.group(0))
print('KFW-URLs:', sorted(urls))
kfw455 = next((u for u in sorted(urls, key=len, reverse=True) if '455' in u), None)
if kfw455:
    b = fetch(kfw455, 'kfw_455b_010127.html')
    if b:
        t = clean(b)
        (RAW/'kfw_455b_010127_clean.txt').write_text(t, encoding='utf-8')
        for n in ['Antragstellung ist auch in 2027 wieder möglich','Die Förderung startet daher erst im Verlauf des Jahres 2027','Diesen Zuschuss können Sie nicht mehr beantragen','noch nicht mit Ihrem Vorhaben begonnen','ausgeschöpft','4.000','Wohneinheit','Haushaltsmittel','Bundeshaushalt 2027','wieder möglich','keine Anträge']:
            print(f'  KFW455 {n!r}: {t.count(n)}')
        i = t.find('Antragstellung ist auch in 2027')
        print('  KFW455 Kontext:', (t[max(0,i-150):i+500] if i>=0 else 'Wiederöffnungs-Satz NOT FOUND')[:650])

# 6. MV-RL: LFI Produktseite + RL-Lesefassung-PDF
b = fetch('https://www.lfi-mv.de/foerderfinder/personenaufzuege-und-lifte-barrierearmes-wohnen','lfi_mv_page_010127.html')
if b:
    t = clean(b)
    (RAW/'lfi_mv_page_010127_clean.txt').write_text(t, encoding='utf-8')
    res['lfi_2027_count'] = t.count('2027')
    print('LFI-MV Seite: 2027:', res['lfi_2027_count'], '| außer Kraft:', t.count('außer Kraft'))
b = fetch('https://www.lfi-mv.de/export/sites/lfi/.galleries/personenaufzuege-und-lifte-barrierearmes-wohnen/lesefassung-richtlinie-inkl-aenderungserlasse.pdf','mv_rl_lesefassung_010127.pdf')
if b:
    res['mv_rl_pdf_bytes'] = len(b)
    print('MV-RL-PDF bytes:', len(b), '(29.12: 45.863 — Fall b wenn byte-identisch)')

(BASE/'fetch_summary_010127.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('SUMMARY-OK')
