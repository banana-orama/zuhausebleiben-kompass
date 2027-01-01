import pathlib, json
RESULTS = []
def rep(path, old, new, expect=1):
    p = pathlib.Path(path); s = p.read_text(encoding='utf-8')
    n = s.count(old)
    if n != expect: RESULTS.append((path, old[:50], f'MISS {n}')); return
    p.write_text(s.replace(old,new), encoding='utf-8'); RESULTS.append((path, old[:50], 'OK'))

for r, stand in [('bayern','16.11.2026'), ('nrw','13.11.2026')]:
    f = f'data/region-{r}.json'
    rep(f, f'"q": "Ist der KfW-Zuschuss 455-B im Jahr 2026 beantragbar?"', '"q": "Ist der KfW-Zuschuss 455-B 2027 beantragbar?"')
    rep(f,
        f'Nein — Stand {stand} schreibt die KfW: „Diesen Zuschuss können Sie nicht mehr beantragen.“ Die Mittel für 2026 sind ausgeschöpft. Für 2027 ist eine Wiederaufnahme möglich, aber nicht zugesagt. Der zinsverbilligte',
        f'Nein — Stand {stand} schreibt die KfW: „Diesen Zuschuss können Sie nicht mehr beantragen.“ Die Mittel für 2026 sind ausgeschöpft. Die Wiederöffnung für 2027 ist bestätigt („Antragstellung ist auch in 2027 wieder möglich“), der Förderstart erfolgt aber „erst im Verlauf des Jahres 2027“; konkrete Konditionen standen bei unserer Prüfung am 1. Januar 2027 noch nicht auf der Produktseite. Der zinsverbilligte')
for path, old, status in RESULTS: print(('PASS' if status=='OK' else 'FAIL'), '|', path, '|', old, '→', status)
for fp in ['data/region-bayern.json','data/region-nrw.json']:
    json.loads(pathlib.Path(fp).read_text(encoding='utf-8')); print('JSON-VALID:', fp)
