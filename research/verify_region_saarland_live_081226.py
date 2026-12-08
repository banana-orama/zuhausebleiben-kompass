#!/usr/bin/env python3
"""Live-Readback Region Saarland auf der ÖFFENTLICHEN URL (Deploy-Poll, 08.12.2026).
Commit 038827d52f629d453f95603e9ffa7206cc5049c7 / CI-Run 48076600085."""
import re, html as hm, subprocess, sys, time
from pathlib import Path

BASE = 'https://zuhausebleiben-kompass.de'
FAILS = []
def check(name, ok, detail=''):
    print(('PASS' if ok else 'FAIL') + f'  {name}' + (f'  [{detail}]' if detail else ''))
    if not ok: FAILS.append(name)

def fetch(url, binary=False):
    r = subprocess.run(['curl', '-sS', '-L', '--max-time', '60', '-A',
                        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36', url],
                       capture_output=True)
    data = r.stdout
    return data if binary else data.decode('utf-8', errors='replace')

# Deploy-Poll: neue URL bis 200 (Pages lag!)
status = None
for i in range(40):
    raw = fetch(BASE + '/region/saarland.html')
    if 'Umbau und Förderung im Saarland' in raw:
        status = 200
        print(f'deploy live ab Poll {i + 1}')
        break
    time.sleep(20)
check('deploy: /region/saarland.html mit Inhalt', status == 200)

page_raw = raw
page = hm.unescape(page_raw)
page_plain = re.sub(r'\s+', ' ', re.sub(r'(?s)<[^>]+>', ' ', page)).replace('\u00a0', ' ')

check('robots index,follow', '<meta name="robots" content="index,follow"' in page_raw)
check('canonical', '<link rel="canonical" href="https://zuhausebleiben-kompass.de/region/saarland.html"' in page_raw)

core = ['maximal 7.500 Euro', 'maximal 11.250 Euro', 'maximal 5.000 Euro',
        'gilt bis zum 31.12.2027', 'vom 24. Juni 2026', '32.000 €', '48.000 €',
        '7.800 €', '1.300 €', '32.100 €', '48.200 €', '55.800 €',
        'Mindestens zwei vergleichbare Kostenvoranschläge', 'acht Pflegestützpunkte',
        'Diesen Zuschuss können Sie nicht mehr beantragen', 'nicht zugemutet werden kann',
        'Sie dürfen einen Vertrag erst abschließen', 'Einbau eines Treppenlifts',
        'alte RL-Version', 'geprüft am 08.12.2026']
for n in core:
    check('live: ' + n[:55], n in page_plain)

check('checked_at ×15', page_raw.count('geprüft 2026-12-08') == 15, str(page_raw.count('geprüft 2026-12-08')))
for n in ['6.230', '16.480', 'awinmid', 'data-partner-placement']:
    check('absenz live: ' + n, n not in page_raw, f'count={page_raw.count(n)}')
check('absenz live: U+00AD', '\u00ad' not in page_raw)

for target in ['/treppenlift-zuschuss.html', '/wohnumfeldverbesserung-beantragen.html', '/treppenlift-mietwohnung.html']:
    check('cta absolut live: ' + target, f'href="https://zuhausebleiben-kompass.de{target}"' in page_raw)

# Hub
hub_raw = fetch(BASE + '/regional.html')
hub = hm.unescape(hub_raw)
hub_plain = re.sub(r'\s+', ' ', re.sub(r'(?s)<[^>]+>', ' ', hub)).replace('\u00a0', ' ')
check('hub live: Saarland-Karte', '/region/saarland.html' in hub_raw)
check('hub live: neue Prosa', 'Hamburg und das Saarland sind als erste Regionen vollständig recherchiert' in hub_plain)
check('hub live: alte Prosa 0×', 'Mecklenburg-Vorpommern und Hamburg sind als erste Regionen' not in hub_plain)
check('hub live: noindex', 'noindex' in re.search(r'<meta name="robots" content="([^"]+)"', hub_raw).group(1))
check('hub live: Saarland-Teaser', 'Neunte ausführlich recherchierte Region' in hub_plain)

# Sitemap exakt 9 Regionen
sm = fetch(BASE + '/sitemap.xml')
region_slugs = sorted(set(re.findall(r'/region/([a-z-]+)\.html', sm)))
expect = sorted(['nordrhein-westfalen', 'bayern', 'sachsen', 'baden-wuerttemberg', 'hessen',
                 'niedersachsen', 'mecklenburg-vorpommern', 'hamburg', 'saarland'])
check('sitemap live: exakt 9 ausgebaut', region_slugs == expect, str(region_slugs))

# RSS/llms unverändert
rss = fetch(BASE + '/rss.xml')
check('rss live: 44 Items', rss.count('<item>') == 44, str(rss.count('<item>')))
llms_status = subprocess.run(['curl', '-sS', '-o', '/dev/null', '-w', '%{http_code}', BASE + '/llms.txt'], capture_output=True, text=True).stdout
check('llms.txt 200', llms_status == '200', llms_status)

print()
print(f'GESAMT: {len(FAILS)} FAILS' + (' — ' + ', '.join(FAILS[:10]) if FAILS else ''))
sys.exit(1 if FAILS else 0)
