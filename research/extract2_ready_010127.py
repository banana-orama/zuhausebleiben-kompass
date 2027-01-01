import re, html, pathlib, json, urllib.request

RAW = pathlib.Path('research/evidence/0101-ready-to-fire-010127/raw')
UA = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'}

def clean(b, iso=False):
    t = b.decode('iso-8859-1','replace') if iso else b.decode('utf-8','replace')
    t = html.unescape(t); t = t.replace('\u00ad','')
    t = re.sub(r'<script[^>]*>.*?</script>',' ',t,flags=re.S); t = re.sub(r'<style[^>]*>.*?</style>',' ',t,flags=re.S)
    t = re.sub(r'<[^>]+>',' ',t)
    return re.sub(r'\s+',' ',t)

# A. gii SGB XI Header block + §42a body
t = clean((RAW/'gii_sgb11_gesamtausgabe_010127.html').read_bytes(), iso=True)
i = t.find('geändert durch')
print('SGB11-HEADERBLOCK:', t[max(0,i-80):i+220] if i>=0 else 'not found')
t42 = clean((RAW/'gii_sgb11_42a_010127_tmp.html').read_bytes(), iso=True) if (RAW/'gii_sgb11_42a_010127_tmp.html').exists() else None
try:
    req = urllib.request.Request('https://www.gesetze-im-internet.de/sgb_11/__42a.html', headers=UA)
    b42 = urllib.request.urlopen(req, timeout=30).read()
    (RAW/'gii_sgb11_42a_010127.html').write_bytes(b42)
    t42 = clean(b42, iso=True)
    print('§42a needle aufgehoben:', t42.count('aufgehoben'), '| Gemeinsamer Jahresbetrag:', t42.count('Gemeinsamer Jahresbetrag'), '| 3539/3 539:', t42.count('3 539')+t42.count('3.539'))
    print('§42a core:', t42[t42.find('(1)'):t42.find('(1)')+400])
except Exception as e:
    print('§42a ERR:', type(e).__name__, getattr(e,'code',''))

# B. §39b rest (Absätze 2-3 voll)
t39b = clean((RAW/'gii_sgb11_39b_010127.html').read_bytes(), iso=True)
i = t39b.find('(2)')
print('--- §39b (2)+ ---')
print(t39b[i:i+1100])
(RAW/'gii_sgb11_39b_clean_010127.txt').write_text(t39b, encoding='utf-8')

# C. §45b Rest (Bestandsschutz/Absätze)
t45 = clean((RAW/'gii_sgb11_45b_010127.html').read_bytes(), iso=True)
print('--- §45b keys: 393:', t45.count('393'), '| Kalendervierteljahr:', t45.count('Kalendervierteljahr'), '| 30. Juni 2028:', t45.count('30. Juni 2028'), '| Pflegebegleitung:', t45.count('Pflegebegleitung'))
(RAW/'gii_sgb11_45b_clean_010127.txt').write_text(t45, encoding='utf-8')

# D. FULL Ziel-Strings der 4 PNOG-Artikel (intro/sections/faq candidates)
def full_strings(slug, keys):
    j = json.loads(pathlib.Path(f'content-ready/{slug}.json').read_text(encoding='utf-8'))
    out = []
    def walk(o, path=''):
        if isinstance(o, dict):
            for k,v in o.items(): walk(v, path+'.'+str(k))
        elif isinstance(o, list):
            for n,v in enumerate(o): walk(v, f'{path}[{n}]')
        elif isinstance(o, str):
            if any(k in o for k in keys): out.append((path, o))
    walk(j)
    return out

print('=== UEBBERBRUECKUNG intro + 2027-strings ===')
for path, s in full_strings('ueberbrueckungsbetrag-pflegekasse', ['2027','42a','131','Entlastung']):
    print(f'[{path}] {s[:700]}')
print()
print('=== VERHINDERUNGSPFLEGE 2027/131/45b-strings ===')
for path, s in full_strings('verhinderungspflege-tagespflege-ueberblick', ['1. Januar 2027','131','45b','Bestandsschutz']):
    print(f'[{path}] {s[:700]}')
print()
print('=== HAUSNOTRUF-UEBERNAHME 45b/131-strings ===')
for path, s in full_strings('hausnotruf-uebernahme-pflegekasse', ['131','45b','Bestandsschutz','30. Juni 2028']):
    print(f'[{path}] {s[:700]}')
print()
print('=== FOERDERUNG-OHNE-PG sobald-String ===')
for path, s in full_strings('treppenlift-foerderung-ohne-pflegegrad', ['sobald das Gesetz in Kraft']):
    print(f'[{path}] {s[:700]}')

# E. KfW-Sweep: exakte aktuelle Strings je Datei
print('=== KFW-455B-CURRENT-STRINGS ===')
pats = ['Sollten im Jahr 2027','bleibt es offen','ausgeschöpft','Wiederaufnahme gilt die Bedingung']
for f in ['region-baden-wuerttemberg','region-bayern','region-brandenburg','region-hamburg','region-hessen','region-mecklenburg-vorpommern','region-niedersachsen','region-nrw','region-saarland','region-sachsen']:
    s = pathlib.Path(f'data/{f}.json').read_text(encoding='utf-8')
    hits = []
    for p in ['Sollten im Jahr 2027 erneut Bundesmittel','Für 2027 bleibt es offen','deren Zuschuss für Barrierereduzierung 2026 ausgeschöpft ist','In der hohen Nachfrage']:
        for m in re.finditer(re.escape(p), s):
            i = m.start()
            hits.append(f'  [{p[:35]}] …{s[max(0,i-180):i+300]}…')
    if hits:
        print(f'-- {f} --')
        print('\n'.join(hits))
s = pathlib.Path('data/content.json').read_text(encoding='utf-8')
for p in ['Eine Wiederöffnung hängt an neuen Bundesmitteln','Der frühere KfW-Zuschuss 455-B ist seit 31.07.2026']:
    for m in re.finditer(re.escape(p), s):
        i = m.start()
        print(f'-- content.json [{p[:35]}] …{s[max(0,i-120):i+330]}…')
