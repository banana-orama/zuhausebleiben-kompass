#!/usr/bin/env python3
"""Quote-Gate für den Band-/SERP-Recheck 29.12.2026 (Wartungs-Cluster-Einheit).
Jedes Zitat des 29.12-Ledgers muss verbatim im bereinigten Evidenz-HTML stehen.
Gleiche Bereinigung wie verify_wartung_quotes_251226.py (html.unescape, Tags strip,
U+00AD strip, Whitespace kollabieren, Leerzeichen vor Satzzeichen entfernen).
Lauf: python3 research/verify_wartung_band_291226.py"""
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / 'research/wartung-band-291226-ledger.json'
EVDIR = ROOT / 'research/evidence/wartung-band-291226'

def clean(raw: bytes) -> str:
    try:
        t = raw.decode('utf-8')
    except UnicodeDecodeError:
        t = raw.decode('cp1252', errors='replace')
    t = html.unescape(t)
    t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', t, flags=re.S | re.I)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = t.replace('\u00ad', '')
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r'\s+([.,;:!?])', r'\1', t)
    return t

def norm(s: str) -> str:
    s = s.replace('\u00ad', '')
    s = re.sub(r'\s+', ' ', s)
    s = re.sub(r'\s+([.,;:!?])', r'\1', s)
    return s

data = json.loads(LEDGER.read_text(encoding='utf-8'))
pass_n = 0
fail = []
for src in data['sources']:
    ev = EVDIR / src['evidence']
    if not ev.exists():
        fail.append(f"[{src['n']}] evidence missing: {src['evidence']}")
        continue
    t = clean(ev.read_bytes())
    for q in src['quotes']:
        if norm(q) in t:
            pass_n += 1
        else:
            fail.append(f"[{src['n']}] quote NOT verbatim: {q[:100]}")
print(f'quotes: {pass_n} PASS, {len(fail)} FAIL')
for f in fail:
    print('  FAIL', f)
sys.exit(1 if fail else 0)
