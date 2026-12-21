#!/usr/bin/env python3
"""Verify-Gate: PNOG-Bundesrat-Flip 18.12.2026 (Cron 14:23).

Prueft gegen den LAUNCH-dist (build:launch vor diesem Script):
 1. Artikel 1 verhinderungspflege-tagespflege-ueberblick: neuer Bundesrat-Beschluss-Satz
    (Zustimmung 18.12. + Entschliessung-Kontext), Flip-Heading, neue Quelle [12]
    (bundesrat.de KOMPAKT), checked_at 2026-12-18, alte Caveat-Formulierungen 0x.
 2. Artikel 2 treppenlift-foerderung-ohne-pflegegrad: Flip-Satz (Zustimmung des
    Bundesrates am 18. Dezember 2026), Abrufstand 18.12.2026, Quelle [30] getauscht,
    Bestandsschutz-Satz unberuehrt, alte Formulierungen 0x.
 3. JSON-vs-HTML-Vollstaendigkeit der geaenderten Schluessel (Prosa-Needles im
    gerenderten Text nach Sup-Strip/[n]-Strip/Whitespace-Normalisierung).
 4. llms-full.txt traegt beide neuen Absaetze; robots/canonical beider Seiten.
"""
import json, re, html, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
fails = []
passes = 0

def check(label, cond):
    global passes
    if cond:
        passes += 1
    else:
        fails.append(label)
        print(f"FAIL: {label}")

def clean_html(raw):
    raw = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', raw, flags=re.S)
    raw = re.sub(r'<sup[^>]*>.*?</sup>', ' ', raw, flags=re.S)
    raw = re.sub(r'<[^>]+>', ' ', raw)
    raw = html.unescape(raw)
    raw = re.sub(r'\s+', ' ', raw)
    raw = re.sub(r'\s+([.,;:!?])', r'\1', raw)
    return raw

def strip_needle(s):
    s = html.unescape(s)
    s = re.sub(r'\[\d+\]', '', s)
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'\s+([.,;:!?])', r'\1', s)
    return s

A1 = 'verhinderungspflege-tagespflege-ueberblick.html'
A2 = 'treppenlift-foerderung-ohne-pflegegrad.html'
p1 = clean_html((DIST / A1).read_text(encoding='utf-8'))
p2 = clean_html((DIST / A2).read_text(encoding='utf-8'))
raw1 = (DIST / A1).read_text(encoding='utf-8')
raw2 = (DIST / A2).read_text(encoding='utf-8')
j1 = json.load(open(ROOT / 'content-ready/verhinderungspflege-tagespflege-ueberblick.json'))
j2 = json.load(open(ROOT / 'content-ready/treppenlift-foerderung-ohne-pflegegrad.json'))

# --- 1) Neue Needles Artikel 1 (Satzfassung seit Korrektur-Commit 7626a04:
#        Beschluss-Wortlaut exakt nach BR-Drs 727/26(B), nicht "zugestimmt")
n1 = [
 'Der Bundesrat hat das Gesetz am 18. Dezember 2026 passieren lassen',
 'fasste eine begleitende Entschließung, in der er an einzelnen Regelungen Kritik äußert und Vorschläge unterbreitet, ohne das Gesetz zu ändern',
 'die wesentlichen Änderungen treten zum 1. Januar 2027 in Kraft',
 'Was sich zum 1. Januar 2027 ändert – und was heute gilt',
]
for n in n1:
    check(f'A1 needle: {n[:50]}', strip_needle(n) in p1)

# Quelle [12] getauscht
s12 = j1['sources'][11]
check('A1 [12] URL = bundesrat KOMPAKT', 'bundesrat.de/DE/plenum/bundesrat-kompakt/26/1071/1071-pk.html' in s12['url'])
check('A1 [12] checked_at 2026-12-18', s12['checked_at'] == '2026-12-18')
check('A1 bundesrat URL im HTML', 'https://www.bundesrat.de/DE/plenum/bundesrat-kompakt/26/1071/1071-pk.html' in raw1)
check('A1 pflege.de-2027-URL 0x', 'pflege-2027' not in raw1)
check('A1 geprüft 2026-12-18 im Quellen-HTML', raw1.count('2026-12-18') >= 1)

# Alte Formulierungen 0x
o1 = ['abschließende Beratung im Bundesrat ist für den 18. Dezember 2026 vorgesehen',
      'können sich Inhalte und Termine noch ändern',
      'Was sich ändern könnte']
for n in o1:
    check(f'A1 Absenz: {n[:45]}', n not in p1 and n not in raw1)

# JSON-vs-HTML: alle Absaetze von Sektion 5 (flipped) vollständig
sec5 = j1['sections'][5]
for pi, para in enumerate(sec5['paragraphs']):
    frag = strip_needle(para)[:120]
    check(f'A1 sec5 p{pi} im HTML', frag in p1)

# --- 2) Neue Needles Artikel 2
n2 = [
 'Erstens ist das Gesetz beschlossen — Bundestag 11. Dezember 2026, Zustimmung des Bundesrates am 18. Dezember 2026 —, tritt aber erst zum 1. Januar 2027 in Kraft',
 'haben wir am 18.12.2026 geprüft und aktualisiert — der Bundesrat hat dem Gesetz am 18.12.2026 zugestimmt',
]
for n in n2:
    check(f'A2 needle: {n[:50]}', strip_needle(n) in p2)

s30 = j2['sources'][29]
check('A2 [30] URL = bundesrat KOMPAKT', 'bundesrat.de/DE/plenum/bundesrat-kompakt/26/1071/1071-pk.html' in s30['url'])
check('A2 [30] checked_at 2026-12-18', s30['checked_at'] == '2026-12-18')
check('A2 bundesrat URL im HTML', 'https://www.bundesrat.de/DE/plenum/bundesrat-kompakt/26/1071/1071-pk.html' in raw2)
check('A2 pflege.de-2027-URL 0x', 'pflege-2027' not in raw2)
check('A2 geprüft 2026-12-18 im Quellen-HTML', raw2.count('2026-12-18') >= 1)

o2 = ['abschließende Beratung im Bundesrat ist für den 18. Dezember 2026 vorgesehen',
      'können sich Inhalte und Termine noch ändern',
      'am 15.12.2026 geprüft und aktualisiert',
      'vom Bundestag beschlossen, aber noch nicht in Kraft']
for n in o2:
    check(f'A2 Absenz: {n[:45]}', n not in p2 and n not in raw2)

# Unberuehrt: Bestandsschutz + Abrufdatum-Satz-Start
check('A2 Bestandsschutz-Satz unberuehrt', strip_needle('Zweitens sieht das Gesetz einen Bestandsschutz vor') in p2)
check('A2 Abrufstand-Satz-Start unberuehrt', 'Dieser Artikel beschreibt die Rechtslage zum Abrufdatum (11.11.2026)' in p2)

# --- 3) llms-full + robots/canonical
llms = (DIST / 'llms-full.txt').read_text(encoding='utf-8')
check('llms-full: neuer Heading A1', 'Was sich zum 1. Januar 2027 ändert' in llms)
check('llms-full: neuer BR-Satz A1', 'Der Bundesrat hat das Gesetz am 18. Dezember 2026 passieren lassen' in llms)
check('llms-full: Flip-Satz A2', 'Zustimmung des Bundesrates am 18. Dezember 2026' in llms)
for f, path in [(A1, A1), (A2, A2)]:
    raw = (DIST / path).read_text(encoding='utf-8')
    check(f'{f} robots index', '<meta name="robots" content="index,follow"' in raw.replace(', ', ','))
    check(f'{f} canonical', 'rel="canonical"' in raw)

# Alte Caveat-Form generell im gesamten dist?
for h in DIST.rglob('*.html'):
    t = h.read_text(encoding='utf-8', errors='replace')
    if 'können sich Inhalte und Termine noch ändern' in t:
        check(f'Caveat-Rest in {h.name}', False)

print(f"\n{passes} PASS, {len(fails)} FAIL")
sys.exit(1 if fails else 0)
