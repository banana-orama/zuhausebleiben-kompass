# Quotes-Gate 50. Ratgeber wc-hoeher-setzen (28.12.2026)
# Prueft alle Zitate des Ledgers verbatim gegen die bereinigten Evidenz-HTMLs.
import json, re, html, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / 'research' / 'wc-281226-ledger.json'
EVDIR = ROOT / 'research' / 'evidence' / 'wc-281226'

def clean(path):
    raw = path.read_bytes()
    try:
        t = raw.decode('utf-8')
    except UnicodeDecodeError:
        t = raw.decode('latin-1')
    t = html.unescape(t)
    t = t.replace('\u00ad', '').replace('\xa0', ' ')
    t = re.sub(r'<script[^>]*>.*?</script>', ' ', t, flags=re.S | re.I)
    t = re.sub(r'<style[^>]*>.*?</style>', ' ', t, flags=re.S | re.I)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = re.sub(r'\s+', ' ', t)
    return t

fails = 0
total = 0
ledger = json.loads(LEDGER.read_text())
for s in ledger['sources']:
    text = clean(EVDIR / s['evidence'])
    for q in s['quotes']:
        total += 1
        if q not in text:
            fails += 1
            print(f"FAIL [{s['n']}] {s['evidence']}: {q[:90]}...")
print(f"{total - fails}/{total} quotes verbatim PASS, {fails} FAIL")
sys.exit(1 if fails else 0)
