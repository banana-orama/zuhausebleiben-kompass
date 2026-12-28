#!/usr/bin/env python3
"""Förder-Prüflauf 28.12.2026: Fetch aller Kernquellen nach research/evidence/.

Prüffläche (unverändert zum 21.12-Lauf):
 - gesetze-im-internet.de/sgb_11/__40.html            (ISO-8859-1, Entities)
 - kfw.de 455-B  (kanonikal: Bestandsimmobilie + Umlaut-ö + trailing slash)
   -> Neustart-Wache: 25.12-Fall-a-Signal („Antragstellung ist auch in 2027
      wieder möglich") — heute: Signal bestätigt? Konditionen/Beträge live?
 - kfw.de 159    (kanonikal: Bestehende-Immobilie + Umlaut + trailing slash)
 - bundesgesundheitsministerium.de zuschuesse-zur-wohnungsanpassung
 - nrwbank.de barrierefrei-umbauen            (Money-Page-Claim 220.000 €)
 - stmb.bayern.de barrierefreieswohnen        (Money-Page-Claim 10.000 € leistungsfrei)
 - gesetze-im-internet.de/estg/__35a.html     (badumbau-kosten: 20 % / 1.200 €)
 - deutsche-rentenversicherung.de (www-Form) berufliche-reha (ohne-pflegegrad [20])

Je Quelle 1 Retry bei Nicht-200 (Lesson 16.11./26.10.: transienter gii Rate-Limit
und DRV-TLS-Egress-Flackern). Evidence-Dateien: research/evidence/foerder-281226-*.html
"""
import re
import subprocess
import sys
import urllib.parse

EV = '/Users/mac/agentic-business/barrierefrei-leads/research/evidence'
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'

TARGETS = [
    ('foerder-281226-sgb11-40.html',
     'https://www.gesetze-im-internet.de/sgb_11/__40.html'),
    ('foerder-281226-kfw-455b.html',
     'https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestandsimmobilie/Förderprodukte/Altersgerecht-Umbauen-Investitionszuschuss-(455)/'),
    ('foerder-281226-kfw-159.html',
     'https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestehende-Immobilie/Förderprodukte/Altersgerecht-Umbauen-(159)/'),
    ('foerder-281226-bmg-wohnanp.html',
     'https://www.bundesgesundheitsministerium.de/pflege-zu-hause/zuschuesse-zur-wohnungsanpassung'),
    ('foerder-281226-nrwbank.html',
     'https://www.nrwbank.de/de/privatpersonen/wohneigentum-gestalten/barrierefrei-umbauen'),
    ('foerder-281226-stmb.html',
     'https://www.stmb.bayern.de/wohnen/wohnraum_nutzen/barrierefreieswohnen/'),
    ('foerder-281226-estg-35a.html',
     'https://www.gesetze-im-internet.de/estg/__35a.html'),
    ('foerder-281226-drv-berufliche-reha.html',
     'https://www.deutsche-rentenversicherung.de/DRV/DE/Reha/Berufliche-Reha/berufliche-reha.html'),
]


def fetch_once(enc_url):
    r = subprocess.run(['curl', '-sS', '-L', '--compressed', '-A', UA,
                        '-w', '\n__STATUS__%{http_code} %{url_effective}',
                        '--max-time', '40', enc_url],
                       capture_output=True)
    return r


fails = []
for fname, url in TARGETS:
    enc = urllib.parse.urlsplit(url)
    enc_url = urllib.parse.urlunsplit((enc.scheme, enc.netloc,
                                       urllib.parse.quote(enc.path, safe='/@()%,;~$!&+=:'),
                                       enc.query, ''))
    attempts = []
    raw = b''
    code, final_url = 'ERR', url
    for attempt in (1, 2):
        r = fetch_once(enc_url)
        out = r.stdout
        m = re.search(rb'\n__STATUS__(\d{3}) (https?://\S+)$', out)
        if m:
            code = m.group(1).decode()
            final_url = m.group(2).decode('utf-8', 'replace')
            raw = out[:m.start()]
        else:
            code = 'ERR'
            final_url = r.stderr.decode('utf-8', 'replace')[:120]
            raw = out
        attempts.append(code)
        if code == '200':
            break
    if code != '200':
        fails.append((fname, attempts, url))
    open(f'{EV}/{fname}', 'wb').write(raw)
    print(f'{code}  {fname}  {len(raw)}B  (attempts {attempts})')
    print(f'     final: {final_url}')
    head = raw[:8000].decode('utf-8', 'replace')
    canon = re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', head)
    title = re.search(r'<title>([^<]{0,150})', head)
    if canon:
        print(f'     canonical: {canon.group(1)}')
    if title:
        print(f'     title: {title.group(1).strip()[:110]}')

print()
if fails:
    print(f'FETCH-FAILS: {len(fails)}: {fails}')
    sys.exit(1)
print('Alle 8 Quellen HTTP 200 gezogen (Evidence in research/evidence/).')
