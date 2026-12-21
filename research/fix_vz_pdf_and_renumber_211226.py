#!/usr/bin/env python3
"""Förder-Prüflauf 21.12.2026 — VZ-PDF-Link-Rot-Fix (treppenlift-mietwohnung).

Befund: Quelle [5] „Entscheidungshilfe für den Erwerb von Treppenliften (PDF)“
(2024-09-URL) antwortet 404; die allein gefundene Neu-URL der Suchmaschine
(2020-06/Checkliste…) ist ebenfalls 404. Wayback-Snapshot 05.08.2025 existiert,
lebende VZ-Seiten tragen die Aussage nur abgeschwächt (10711: „kann es sein, dass
Sie die Zustimmung der Miteigentümer:innen oder des Vermieters brauchen“) — die
PDF-Schärfe („müssen … vor Einbau ebenfalls zustimmen“) ist ohne lebenden Träger.

Fix nach 23.11-Präzedenz (tote Quelle raus, Aussage auf Primärquellen präzisiert,
kein Wortzitat ohne lebenden Träger):
 - Quelle [5] GELÖSCHT; Single-Pass-Renumber [6]→[5], [7]→[6] (Titel-Präfixe + Textsups).
 - intro: „…das Einverständnis der Miteigentümer oder anderen Mieter.[5]“
   → „…die Zustimmung der übrigen Wohnungseigentümer.[2]“ (§ 20 Abs. 2 WEG, bereits [2]).
 - sections[0]/paragraphs[3]: VZ-Verbatim-Zitat entfernt; Paraphrase mit [1][2]
   (§ 554 BGB + § 20 Abs. 2 WEG), Mietvertrag-Satz erhalten.
 - sections[5]/bullets[0]: [5] → [4] (VZ 10711 — heute abgerufen, Mehrparteienhaus-
   Zustimmungssatz verbatim lokalisiert; checked_at → 2026-12-21).
Atomar: alle Edits in einem Pass, Zähler-Assertions, JSON-Parser-Check am Ende.
"""
import json
import re
import sys

PATH = '/Users/mac/agentic-business/barrierefrei-leads/content-ready/treppenlift-mietwohnung.json'
txt = open(PATH, encoding='utf-8').read()

before_sources = len(json.loads(txt)['sources'])

# ---------- 1) [5]-Quellenblock löschen (Zeilen 166–170: {,title,url,checked_at,}) ----------
block = re.compile(
    r'\n    \{\n      "title": "Verbraucherzentrale: Entscheidungshilfe für den Erwerb von Treppenliften \(PDF\)",\n'
    r'      "url": "https://www\.verbraucherzentrale\.de/sites/default/files/2024-09/entscheidungshilfe-fur-den-erwerb-von-treppenlifte\.pdf",\n'
    r'      "checked_at": "2026-10-16"\n    \},')
txt2, n_block = block.subn('', txt)
assert n_block == 1, f'[5]-Block nicht genau 1x gefunden: {n_block}'

# ---------- 2) Single-Pass-Renumber [6]→[5], [7]→[6] ----------
ren = re.compile(r'\[(6|7)\]')
txt3, n_ren = ren.subn(lambda m: '[' + str(int(m.group(1)) - 1) + ']', txt2)
assert n_ren == 20, f'Renumber-Umfang unerwartet: {n_ren} (erwartet 20 = 14+6)'

# ---------- 3) Textstellen ----------
def swap(t, old, new, label):
    assert t.count(old) == 1, f'{label}: old nicht genau 1x ({t.count(old)}): {old[:60]}…'
    return t.replace(old, new, 1)

txt4 = swap(
    txt3,
    'die Erlaubnis des Vermieters – und in einem Haus mit gemeinschaftlichem Treppenhaus zusätzlich das Einverständnis der Miteigentümer oder anderen Mieter.[5]',
    'die Erlaubnis des Vermieters – und in einem Haus mit gemeinschaftlichem Treppenhaus zusätzlich die Zustimmung der übrigen Wohnungseigentümer.[2]',
    'intro')

txt5 = swap(
    txt4,
    'Gemeinschaftliches Treppenhaus (Miete oder Eigentum): Die Verbraucherzentrale hält fest, dass in einem gemeinschaftlichen Treppenhaus „die Miteigentümer oder andere Mieter vor Einbau ebenfalls zustimmen“ müssen.[5] Die Treppe ist bei Mehrfamilienhäusern meist Gemeinschaftseigentum – der eigene Wohnungsmietvertrag deckt den Einbau in die Treppe dann nicht ab.*',
    'Gemeinschaftliches Treppenhaus (Miete oder Eigentum): Die Treppe ist bei Mehrfamilienhäusern meist Gemeinschaftseigentum. Bauliche Veränderungen daran brauchen die Zustimmung der übrigen Wohnungseigentümer (§ 20 Abs. 2 WEG); die Erlaubnis des Vermieters kommt zusätzlich hinzu – der eigene Wohnungsmietvertrag deckt den Einbau in die Treppe dann nicht ab.[1][2]*',
    'sections[0]/paragraphs[3]')

txt6 = swap(
    txt5,
    'Wohnsituation feststellen: Miete, Eigentumswohnung oder gemeinsames Treppenhaus – daraus folgt, wer zustimmen muss.[1][2][5]',
    'Wohnsituation feststellen: Miete, Eigentumswohnung oder gemeinsames Treppenhaus – daraus folgt, wer zustimmen muss.[1][2][4]',
    'sections[5]/bullets[0]')

# ---------- 4) VZ-10711 checked_at → heute ----------
ca_old = '"checked_at": "2026-10-16"\n    },\n    {\n      "title": "pflege.net'
assert ca_old in txt6, 'Anker für VZ-10711-checked_at nicht gefunden'
# [4] VZ-10711 ist der Block direkt VOR dem (ehem. [5]) gelöschten Block:
# nach der Löschung folgt auf VZ-10711-Block direkt der pflege.net-Block (ehem. [6]→[5]).
ca_new = '"checked_at": "2026-12-21"\n    },\n    {\n      "title": "pflege.net'
txt7 = txt6.replace(ca_old, ca_new, 1)

# ---------- 5) Assertions ----------
art = json.loads(txt7)
assert len(art['sources']) == before_sources - 1 == 6, f'sources: {len(art["sources"])}'
assert art['sources'][4]['title'].startswith('pflege.net'), art['sources'][4]['title'][:40]
assert art['sources'][5]['title'].startswith('treppenliftwissen'), art['sources'][5]['title'][:40]
assert art['sources'][3]['checked_at'] == '2026-12-21', art['sources'][3]['checked_at']
low = txt7.lower()
assert 'entscheidungshilfe' not in low, 'Entscheidungshilfe-Referenz verblieben'
assert 'vor Einbau ebenfalls zustimmen' not in txt7, 'PDF-Wortzitat verblieben'
assert '[7]' not in txt7, '[7]-Referenz verblieben'
assert len(re.findall(r'\[5\]', txt7)) == 14, f'[5]-Count: {len(re.findall(r"[5]", txt7))} (erwartet 14: 13 Textsups + 1 Titel)'
assert 'Einverständnis der Miteigentümer' not in txt7, 'Miteigentümer-Einverständnis-Echo verblieben'

open(PATH, 'w', encoding='utf-8').write(txt7)
print('OK — Fix appliziert:')
print(f'  [5]-Block gelöscht ({n_block}), Renumber {n_ren} Vorkommen, 3 Textstellen, VZ-10711 checked_at → 2026-12-21')
print(f'  sources: {before_sources} → {len(art["sources"])}')
print(f'  JSON parse OK, alle Zähler-Assertions PASS')
