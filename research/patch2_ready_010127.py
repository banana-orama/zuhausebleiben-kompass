import pathlib, json, re

RESULTS = []
def rep(path, old, new, expect=1):
    p = pathlib.Path(path); s = p.read_text(encoding='utf-8')
    n = s.count(old)
    if n != expect:
        RESULTS.append((path, old[:55], f'MISS count={n}')); return
    p.write_text(s.replace(old, new), encoding='utf-8')
    RESULTS.append((path, old[:55], 'OK'))

f = 'data/region-sachsen.json'
rep(f,
 'Die KfW schreibt auf der Produktseite: „Wegen der hohen Nachfrage sind die Fördermittel für Maßnahmen zur Barrierereduzierung bereits ausgeschöpft. Ab sofort können Sie daher keine Anträge mehr im Produkt „Altersgerecht Umbauen – Barrierereduzierung“ (455-B) stellen.“ Laufende Anträge sind nicht betroffen. Für 2027 bleibt eine Wiederaufnahme möglich, aber nicht zugesagt.',
 'Die KfW schreibt auf der Produktseite: „Diesen Zuschuss können Sie nicht mehr beantragen.“ Die Wiederöffnung für 2027 ist bestätigt: „Antragstellung ist auch in 2027 wieder möglich“, die Förderung startet aber „erst im Verlauf des Jahres 2027“; konkrete Konditionen und Beträge standen bei unserer Prüfung am 1. Januar 2027 noch nicht auf der Produktseite.')
rep(f, 'Weg 4: KfW — Zuschuss gestoppt, Kredit verfügbar (Stand 24.11.2026)',
        'Weg 4: KfW — Zuschuss gestoppt, Wiederöffnung 2027 bestätigt (Stand 01.01.2027)')
rep(f, '"q": "Ist der KfW-Zuschuss 455-B im Jahr 2026 beantragbar?"',
        '"q": "Ist der KfW-Zuschuss 455-B 2027 beantragbar?"')
rep(f,
 'Nein — Stand 24.11.2026 schreibt die KfW: „Wegen der hohen Nachfrage sind die Fördermittel für Maßnahmen zur Barrierereduzierung bereits ausgeschöpft.“ Neue Anträge im Produkt 455-B sind nicht mehr möglich, laufende Anträge sind nicht betroffen. Der zinsverbilligte',
 'Nein — die KfW schreibt: „Diesen Zuschuss können Sie nicht mehr beantragen.“ Die Wiederöffnung für 2027 ist bestätigt („Antragstellung ist auch in 2027 wieder möglich“), der Förderstart erfolgt aber „erst im Verlauf des Jahres 2027“; konkrete Konditionen standen bei unserer Prüfung am 1. Januar 2027 noch nicht auf der Produktseite. Der zinsverbilligte')
rep(f, '(Ausschöpfungswortlaut, keine neuen Anträge, laufende Anträge unberührt)',
        '(Antragsstopp-Wortlaut, Wiederöffnung 2027 bestätigt, Förderstart im Jahresverlauf)')

f = 'content-ready/wc-hoeher-setzen.json'
rep(f, '"10 %, min. 5 €, max. 10 €",\n            "Zuzahlungsgrenze je Hilfsmittel"',
        '"10 %, min. 7,50 €, max. 15 €",\n            "Zuzahlungsgrenze je Hilfsmittel (bis 2026: min. 5 €, max. 10 €)"')

f = 'data/cross-links.json'
rep(f, 'trägt das PNOG-Summary (Was sich zum 1. Januar 2027 ändert)', 'trägt das PNOG-Summary (Was sich zum 1. Januar 2027 geändert hat)')

for path, old, status in RESULTS:
    print(('PASS' if status=='OK' else 'FAIL'), '|', path, '|', old, '→', status)
for fp in ['data/region-sachsen.json','content-ready/wc-hoeher-setzen.json','data/cross-links.json']:
    json.loads(pathlib.Path(fp).read_text(encoding='utf-8')); print('JSON-VALID:', fp)

# Rest-Scan runde 2
allfiles = list(pathlib.Path('content-ready').glob('*.json')) + list(pathlib.Path('data').glob('*.json'))
print('=== REST-SCAN 2 ===')
for pat in ['ausgeschöpft. Ab sofort','Wegen der hohen Nachfrage','laufende Anträge sind nicht betroffen','laufende Anträge unberührt','min. 5 €, max. 10 €",\n            "Zuzahlungsgrenze je Hilfsmittel"','nicht zugesagt','mindestens jedoch 5 Euro','Ab dem 1. Januar 2027 gilt die Neufassung','dann mindestens 7,50 und höchstens 15 Euro','beträgt 10 Prozent, mindestens 5']:
    hits = []
    for fp in allfiles:
        s = fp.read_text(encoding='utf-8'); k = s.count(pat)
        if k: hits.append(f'{fp.name}×{k}')
    print(f'  [{sum(int(h.split("×")[1]) for h in hits)}] {pat[:52]}  {", ".join(hits[:5])}')
