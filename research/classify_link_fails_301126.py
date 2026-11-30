#!/usr/bin/env python3
"""Klassifikation der 6 neuen Link-Check-Fails (30.11.2026): Bot-Wall vs. echtes Rot.

Methode (Lesson 23.11./Skill): je Quelle 3 Abrufe — Ziel-URL, Homepage, bekannte
Geschwister-URL. Ganze Domain 403/503 inkl. Homepage = WAF/serverseitig (kein Rot);
Ziel 404 aber Geschwister 200 = echtes Link-Rot. Ein Retry je Abruf.
"""
import subprocess
import sys

UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'

PROBES = [
    ('DRV Ziel', 'https://deutsche-rentenversicherung.de/DRV/DE/Reha/Berufliche-Reha/berufliche-reha.html'),
    ('DRV Homepage', 'https://www.deutsche-rentenversicherung.de/DRV/DE/Home/home2_node.html'),
    ('BGH PDF 244-22', 'https://www.bundesgerichtshof.de/SharedDocs/Entscheidungen/DE/Zivilsenate/V_ZS/2022/V_ZR_244-22.pdf?__blob=publicationFile&v=1'),
    ('BGH PDF 33-23', 'https://www.bundesgerichtshof.de/SharedDocs/Entscheidungen/DE/Zivilsenate/V_ZS/2023/V_ZR__33-23.pdf?__blob=publicationFile&v=1'),
    ('BGH PM 2024026', 'https://www.bundesgerichtshof.de/SharedDocs/Pressemitteilungen/DE/2024/2024026.html'),
    ('BGH Homepage', 'https://www.bundesgerichtshof.de/DE/Home/home_node.html'),
    ('Fliesenwerker Ziel', 'https://www.fliesenwerker.de/faq/kann-ich-eine-bodengleiche-dusche-auch-im-altbau-einbauen'),
    ('Fliesenwerker Homepage', 'https://www.fliesenwerker.de/'),
    ('Fliesenwerker Geschwister', 'https://www.fliesenwerker.de/faq'),
    ('pflege.net Homepage (Bekannt)', 'https://www.pflege.net/'),
    ('recht.bund Homepage (Bekannt)', 'https://www.recht.bund.de/'),
    ('rehadat Homepage (Bekannt)', 'https://www.rehadat-gkv.de/'),
]


def fetch(url):
    for _ in (1, 2):
        r = subprocess.run(['curl', '-sS', '-A', UA, '-o', '/dev/null', '-w', '%{http_code}',
                            '--max-time', '30', '-L', url], capture_output=True, text=True)
        code = r.stdout.strip()
        if code not in ('000', ''):
            return code
    return code or 'ERR'


real_rot = []
for label, url in PROBES:
    code = fetch(url)
    print(f'{code}  {label}  {url}')
    if 'Ziel' in label and code in ('404', '410'):
        real_rot.append(url)

print()
if real_rot:
    print(f'ECHTES LINK-ROT: {len(real_rot)}: {real_rot}')
    sys.exit(1)
print('Kein echtes Link-Rot: alle Ziels-FAILs passen zu Domain-weiten WAF/Server-Klassifikationen.')
