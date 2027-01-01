import pathlib

# ---------- 1. Gist-01.01-Fassungen ----------
kfw = pathlib.Path('operations/kfw455-gist-281226.md').read_text(encoding='utf-8')
kfw = kfw.replace(
 '**Letzte Prüfung:** 2026-12-28 (direkt von kfw.de, Produktseite „Barrierereduzierung – Investitionszuschuss (455-B)“; die Seite wurde zwischen 21.12. und 25.12.2026 umgeschrieben, am 28.12. re-verifiziert)',
 '**Letzte Prüfung:** 2027-01-01 (direkt von kfw.de, Produktseite „Barrierereduzierung – Investitionszuschuss (455-B)“; Seite seit dem 28.12. unverändert — alle Verbatim-Streifen am 01.01. re-verifiziert, Beträge weiterhin nicht auf der Seite)')
kfw = kfw.replace(
 '- Nächste geplante Prüfung: 01.01.2027 (Konditionen-Wache: Beträge/Merkblatt sobald die Seite sie trägt)',
 '- 2027-01-01: Re-Verifikation — Produktseite unverändert zum 28.12-Stand (Wiederöffnungs-/Stopp-Sätze 1× live, „4.000“/„Wohneinheit“/„Haushaltsmittel“ weiter 0×).\n- Nächste geplante Prüfung: laufend (Konditionen-Wache: Beträge/Merkblatt sobald die Seite sie trägt)')
pathlib.Path('operations/kfw455-gist-010127.md').write_text(kfw, encoding='utf-8')
print('kfw455-gist-010127.md:', len(kfw), 'chars, Prüfung-Zeile aktualisiert:', '2027-01-01 (direkt von kfw.de' in kfw)

vp = pathlib.Path('operations/gist-verhinderungspflege-151226.md').read_text(encoding='utf-8')
vp = vp.replace(
 '**Letzte Prüfung:** 2026-12-18 (gesetze-im-internet.de §§ 39/41/42a/37 SGB XI, BAnz-Bek. v. 14.11.2024, Bundestags-Drucksache 21/9687, Bundesrat-Beschluss 18.12.2026)',
 '**Letzte Prüfung:** 2027-01-01 (gesetze-im-internet.de §§ 39/39b/45b SGB XI NEUFASSUNG live verbatim, § 42a noch Alt-Text; BGBl. 2026 I Nr. 438 vom 30.12.2026, Regelungstext-PDF vom 31.12.2026)')
vp = vp.replace(
 '## Änderung ab 1. Januar 2027 beschlossen (PNOG – Bundestagsbeschluss 11.12.2026, Bundesrat-Zustimmung 18.12.2026)',
 '## Änderung ab 1. Januar 2027 in Kraft (PNOG – verkündet im BGBl. 2026 I Nr. 438 vom 30.12.2026)')
vp = vp.replace(
 'Das Gesetz kann ausgefertigt und verkündet werden und tritt zum überwiegenden Teil am 1. Januar 2027 in Kraft.',
 'Das Gesetz wurde am 30. Dezember 2026 verkündet (BGBl. 2026 I Nr. 438) und ist zum überwiegenden Teil am 1. Januar 2027 in Kraft.')
lines = vp.split('\n')
last_hist = max((i for i, l in enumerate(lines) if l.startswith('- 2026-')), default=None)
if last_hist is not None:
    lines.insert(last_hist + 1,
     '- 2027-01-01: **In Kraft** — Verkündung BGBl. 2026 I Nr. 438 vom 30.12.2026; gii trägt die Neufassung von § 39 (Überbrückungsbetrag 3 539 €, Staffel 1 100/1 650/2 375/3 000), § 39b (Ersatzpflege/Verhinderungspflege, 8 Wochen, keine Voranfrage) und § 45b (Entlastungsbetrag 393 € je Kalendervierteljahr, PG 2–5) verbatim; § 42a Alt-Text noch auf gii (dokumentarische Bearbeitung läuft).')
    vp = '\n'.join(lines)
pathlib.Path('operations/gist-verhinderungspflege-010127.md').write_text(vp, encoding='utf-8')
print('gist-verhinderungspflege-010127.md:', len(vp), 'chars, In-Kraft-Bullet:', 'In Kraft** — Verkündung' in vp)

# ---------- 2. Live-Acceptance-Script ----------
H = "zuhausebleiben-kompass.de"
ART = ['treppenlift-foerderung-ohne-pflegegrad','ueberbrueckungsbetrag-pflegekasse','verhinderungspflege-tagespflege-ueberblick','hausnotruf-uebernahme-pflegekasse','hilfsmittel-dusch-wc-uebernahme','wc-hoeher-setzen','rollator-versicherung-haftpflicht','rollator-auswahl-passform-kosten','hilfsmittel-pflegekasse-uebernahme']
REG = ['baden-wuerttemberg','bayern','brandenburg','hamburg','hessen','mecklenburg-vorpommern','niedersachsen','nordrhein-westfalen','saarland','sachsen']
script = '''#!/usr/bin/env python3
"""Nach-Betreiber-Push-Acceptance Ready-to-Fire 01.01.2027: Poll + Live-Readback + IndexNow x20."""
import json, re, sys, time, urllib.request, urllib.error

HOST = "__H__"
KEY = "0197401362e43b3733658ba62885d702"
ART = __ART__
REG = __REG__
URLS = [f"https://{HOST}/{a}.html" for a in ART] + [f"https://{HOST}/region/{r}.html" for r in REG] + [f"https://{HOST}/"]

NEEDLES = {
 'ueberbrueckungsbetrag-pflegekasse.html': ['Seit dem 1. Januar 2027 ersetzt der Überbrückungsbetrag', 'im BGBl. 2026 I Nr. 438 verkündet', 'ist zum 1. Januar 2027 in Kraft getreten'],
 'verhinderungspflege-tagespflege-ueberblick.html': ['Was sich zum 1. Januar 2027 geändert hat', 'in Kraft getreten.[12][13][14]'],
 'hausnotruf-uebernahme-pflegekasse.html': ['betrug er bis zu 131 Euro monatlich und stand', 'seit dem 1. Januar 2027 richtet sich der Entlastungsbetrag (bis zu 393 Euro je Kalendervierteljahr)'],
 'treppenlift-foerderung-ohne-pflegegrad.html': ['konkret geändert haben, beschreiben die pflegebezogenen Ratgeber zum Überbrückungsbetrag'],
 'wc-hoeher-setzen.html': ['seit dem 1. Januar 2027 mindestens 7,50 Euro, höchstens 15 Euro'],
 'hilfsmittel-dusch-wc-uebernahme.html': ['seit dem 1. Januar 2027 mindestens 7,50, höchstens 15 Euro'],
 'rollator-versicherung-haftpflicht.html': ['„mindestens jedoch 7,50 Euro und höchstens 15 Euro“'],
 'rollator-auswahl-passform-kosten.html': ['seit dem 1. Januar 2027 mindestens 7,50 Euro und höchstens 15 Euro'],
 'hilfsmittel-pflegekasse-uebernahme.html': ['seit dem 1. Januar 2027 mindestens 7,50 und höchstens 15 Euro (Neufassung des § 61 SGB V'],
}
ABS = ['sobald das Gesetz in Kraft getreten', 'Für eine Wiederaufnahme gilt die Bedingung', 'Sollten im Jahr 2027 erneut Bundesmittel', 'mindestens 5, höchstens 10 Euro an der Abgabestelle']

UA = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'}
def get(url):
    for _attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.getcode(), r.read().decode('utf-8', 'replace')
        except Exception:
            time.sleep(5)
    return None, ''

print('POLL bis alle 20 URLs 200 liefern (max ~12 min)…')
deadline = time.time() + 720
while time.time() < deadline:
    codes = {}
    for u in URLS:
        c, _ = get(u); codes[u] = c
    if all(c == 200 for c in codes.values()):
        print('ALLE 200'); break
    bad = [u.split(HOST)[1] for u, c in codes.items() if c != 200]
    print('  warte:', bad[:6], flush=True)
    time.sleep(30)
else:
    print('POLL-TIMEOUT'); sys.exit(2)

fails = []
for a in ART:
    u = f'https://{HOST}/{a}.html'
    c, t = get(u)
    plain = re.sub(r'<[^>]+>', ' ', t)
    if c != 200:
        fails.append(f'{a} HTTP {c}'); continue
    if 'index,follow' not in t: fails.append(f'{a} robots')
    for n in NEEDLES.get(f'{a}.html', []):
        if n not in plain: fails.append(f'{a} NEEDLE fehlt: {n[:50]}')
    for n in ABS:
        if n in plain: fails.append(f'{a} ALT-FORM live: {n[:50]}')
for r in REG:
    u = f'https://{HOST}/region/{r}.html'
    c, t = get(u)
    plain = re.sub(r'<[^>]+>', ' ', t)
    if c != 200:
        fails.append(f'region/{r} HTTP {c}'); continue
    if 'erst im Verlauf des Jahres 2027' not in plain: fails.append(f'region/{r} NEEDLE fehlt')
    for n in ABS[:3]:
        if n in plain: fails.append(f'region/{r} ALT-FORM live: {n[:40]}')
c, t = get(f'https://{HOST}/sitemap.xml')
locs = t.count('<loc>')
print('SITEMAP-LOCS:', locs)
if locs < 72: fails.append(f'sitemap locs {locs} < 72')

if fails:
    print('READBACK FAILS:')
    for f in fails: print(' FAIL:', f)
    sys.exit(1)
print('LIVE-READBACK ALL PASS')

req = urllib.request.Request('https://api.indexnow.org/IndexNow',
    data=json.dumps({'host': HOST, 'key': KEY, 'keyLocation': f'https://{HOST}/indexnow-key.txt', 'urlList': URLS}).encode('utf-8'),
    headers={'Content-Type': 'application/json; charset=utf-8'}, method='POST')
try:
    with urllib.request.urlopen(req, timeout=30) as resp:
        print('INDEXNOW HTTP', resp.status, resp.read(120).decode('utf-8', 'replace'))
except urllib.error.HTTPError as e:
    print('INDEXNOW HTTP', e.code, e.read(120).decode('utf-8', 'replace'))
'''.replace('__H__', H).replace('__ART__', repr(ART)).replace('__REG__', repr(REG))
pathlib.Path('research/verify_ready_fire_live_010127.py').write_text(script, encoding='utf-8')
print('verify_ready_fire_live_010127.py ready')
