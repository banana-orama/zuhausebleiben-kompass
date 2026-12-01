#!/usr/bin/env python3
"""Live readback after deploy: new section, measures, anchors, robots on the 3 changed pages."""
import re
import sys
import time
import urllib.request

BASE = 'https://zuhausebleiben-kompass.de'
CHECKS = {
    '/bad-umbau-barrierefrei.html': [
        'Wie plane ich ein barrierefreies Badezimmer?',
        '120 × 120',
        '150 × 150',
        'mindestens 90 cm',
        '85 cm über Fertigfußboden',
        'Badumbau-Kosten</a>',
        '<meta name="robots" content="index,follow">',
        'DIN Verbraucherrat',
        'mobil-bleiben.de',
        'nullbarriere.de',
        'SeniorBad GmbH',
        'Keine Rechtsvorschrift für Ihr privates Bad',
    ],
    '/tuerbreiten-schwellen-schnellcheck.html': [
        'barrierefreies Bad umbauen</a>',
        'https://zuhausebleiben-kompass.de/bad-umbau-barrierefrei.html',
    ],
    '/wohnumfeldverbesserung-beantragen.html': [
        'barrierefreies Bad umbauen</a>',
        'https://zuhausebleiben-kompass.de/bad-umbau-barrierefrei.html',
    ],
}

def fetch(path):
    req = urllib.request.Request(BASE + path, headers={'User-Agent': 'Mozilla/5.0 (readback)'})
    return urllib.request.urlopen(req, timeout=30).read().decode('utf-8', errors='replace')

expected_total = sum(len(v) for v in CHECKS.values())
for attempt in range(1, 13):
    try:
        page = fetch('/bad-umbau-barrierefrei.html')
    except Exception as e:
        print(f'attempt {attempt}: fetch failed {e}')
        time.sleep(30)
        continue
    if 'Wie plane ich ein barrierefreies Badezimmer?' in page:
        print(f'attempt {attempt}: new H2 live — deploy landed')
        break
    print(f'attempt {attempt}: deploy lag (new H2 not yet live)')
    time.sleep(30)
else:
    print('DEPLOY NOT VISIBLE after retries')
    sys.exit(1)

fails = 0
for path, needles in CHECKS.items():
    html = fetch(path)
    robots = re.search(r'name="robots" content="([^"]+)"', html)
    print(f'\n== {path} | robots={robots.group(1) if robots else "?"}')
    for n in needles:
        hit = n in html
        fails += 0 if hit else 1
        print(f"  {'PASS' if hit else 'FAIL'}  {n}")
print(f'\nTOTAL: {expected_total - fails}/{expected_total} PASS, {fails} FAIL')
sys.exit(1 if fails else 0)
