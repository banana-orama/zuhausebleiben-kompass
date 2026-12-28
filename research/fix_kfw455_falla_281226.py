#!/usr/bin/env python3
"""Förder-Prüflauf 28.12.2026: Belegte sachliche Korrektur KfW 455-B.

Auslöser (Verify-Lauf 28.12): Die KfW-Produktseite 455-B wurde zwischen 21.12.
und 25.12. umgeschrieben (Fall-a-Umbruch) und trägt seitdem NICHT mehr:
 - die „ausgeschöpft“-Begründung für den Antragstopp,
 - den Satz „Laufende Anträge nicht betroffen“ (explizit),
 - die rein konditionale 2027-Formulierung („Sollten … erneut Bundesmittel …“).
Neu auf der Seite (28.12. byte-identisch zu 25.12., Evidenz-Diff belegt):
 „Antragstellung ist auch in 2027 wieder möglich … Im Rahmen der Aufstellung
 des Bundeshaushalts 2027 wurden wieder Bundesmittel für das Programm
 bereitgestellt. Es wird derzeit geprüft, inwiefern die Förderbestimmungen
 für einen Förderstart im Jahr 2027 angepasst werden. Die Förderung startet
 daher erst im Verlauf des Jahres 2027.“
Plus (weiterhin belegt): Stopp-Verbatim „Diesen Zuschuss können Sie nicht
mehr beantragen“, Vorhabenbeginn-Warnung, reserviert-Auszahlungs-Ablauf für
erteilte Förderzusagen.

Diese Korrektur übernimmt den Ratgeber-Teil des Ready-to-Fire-§5-Sweeps
(7 content-ready-Dateien) VOR dem 01.01.-Fenster, weil der Quelltext die
Alt-Claims nicht mehr trägt. Region-Dateien + data/content.json bleiben
bewusst der 01.01.-Einheit (Handover: operations/ready-to-fire-010127.md §5/§7).

Methode: line-scoped exakte Fragment-Ersetzungen im RAW-Text (kein JSON-Roundtrip,
Compact-Format bleibt); je Fragment exakte Trefferzahl asserted; danach
JSON-Validierung + Needle-Absenz-Check über alle 7 Dateien.
"""
import json
import re
import sys

ROOT = '/Users/mac/agentic-business/barrierefrei-leads/content-ready'

EDITS = {
    'bad-umbau-barrierefrei.json': [
        ('Antragstellung ausgesetzt — Fördermittel ausgeschöpft; geprüft am 2. Dezember 2026.[2]',
         'Antragstellung ausgesetzt; Wiederöffnung 2027 von der KfW bestätigt, Förderstart aber erst im Verlauf des Jahres 2027; geprüft am 28. Dezember 2026.[2]'),
        ('Was 455-B und 159 unterscheiden, zeigt der geprüfte Stand vom 2. Dezember 2026: Zum Investitionszuschuss 455-B meldet die direkt abgerufene KfW-Produktseite, dass neue Anträge wegen ausgeschöpfter Fördermittel nicht mehr möglich sind. Bereits gestellte Anträge werden weiter bearbeitet; erteilte Zusagen bleiben reserviert.[2] Ein möglicher Neustart 2027 steht unter der Voraussetzung neuer Bundesmittel und ist nicht zugesagt.[2]',
         'Was 455-B und 159 unterscheiden, zeigt der geprüfte Stand vom 28. Dezember 2026: Zum Investitionszuschuss 455-B meldet die direkt abgerufene KfW-Produktseite: „Diesen Zuschuss können Sie nicht mehr beantragen“ — neue Anträge sind derzeit nicht möglich.[2] Die Wiederöffnung für 2027 ist bestätigt; der Förderstart erfolgt laut KfW aber erst im Verlauf des Jahres 2027, und die Förderbestimmungen werden derzeit angepasst.[2] Mit erteilter Förderzusage bleiben die Mittel reserviert und werden nach Nachweis ausgezahlt.[2]'),
        ('Beim direkten Abruf am 2. Dezember 2026 waren neue Anträge laut KfW wegen ausgeschöpfter Mittel nicht möglich. Bereits gestellte Anträge und Zusagen werden gesondert behandelt. Ein Neustart hängt von neuen Bundesmitteln ab.[2]',
         'Beim direkten Abruf am 28. Dezember 2026 war die Antragstellung gestoppt: „Diesen Zuschuss können Sie nicht mehr beantragen“. Die Wiederöffnung für 2027 ist bestätigt, der Förderstart erfolgt laut KfW aber erst im Verlauf des Jahres 2027. Mit erteilter Förderzusage bleiben die Mittel reserviert und werden nach Nachweis ausgezahlt.[2]'),
    ],
    'badumbau-kosten.json': [
        ('von uns zuletzt direkt geprüft am 21.12.2026.[3] Offen geschrieben ist nur eine mögliche Wiederbelebung, falls 2027 erneut Bundesmittel bereitgestellt werden.[3]',
         'von uns zuletzt direkt geprüft am 28.12.2026.[3] Die Wiederöffnung für 2027 ist von der KfW bestätigt; der Förderstart erfolgt laut KfW aber erst im Verlauf des Jahres 2027, konkrete Konditionen werden derzeit geprüft.[3]'),
    ],
    'bodengleiche-dusche-altbau.json': [
        ('KfW 455-B (Investitionszuschuss Barrierereduzierung) ist nach direkter Prüfung der KfW-Seite am 21. Dezember 2026 wegen ausgeschöpfter Mittel gesperrt; neue Anträge sind nicht möglich, laufende Anträge und erteilte Zusagen bleiben unberührt reserviert.[3]',
         'KfW 455-B (Investitionszuschuss Barrierereduzierung) ist nach direkter Prüfung der KfW-Seite am 28. Dezember 2026 gesperrt: „Diesen Zuschuss können Sie nicht mehr beantragen“ — neue Anträge sind nicht möglich; mit erteilter Förderzusage bleiben die Mittel reserviert und werden nach Nachweis ausgezahlt.[3] Die Wiederöffnung für 2027 ist bestätigt, der Förderstart aber erst im Verlauf des Jahres 2027 vorgesehen.[3]'),
        ('Nein. Nach direkter Prüfung am 21. Dezember 2026 sind die Mittel ausgeschöpft; neue Anträge sind nicht mehr möglich. Laufende Anträge werden bearbeitet, erteilte Zusagen bleiben reserviert. Als Alternative nennt die KfW den Kredit 159',
         'Nein. Nach direkter Prüfung am 28. Dezember 2026 ist die Antragstellung gesperrt: „Diesen Zuschuss können Sie nicht mehr beantragen“. Die Wiederöffnung 2027 ist bestätigt, der Förderstart erfolgt laut KfW aber erst im Verlauf des Jahres 2027; mit erteilter Förderzusage bleiben die Mittel reserviert. Als Alternative nennt die KfW den Kredit 159'),
    ],
    'treppenlift-zuschuss.json': [
        ('KfW-Wortlaut: „Diesen Zuschuss können Sie nicht mehr beantragen“. Laufende Anträge und erteilte Zusagen bleiben unberührt; ein Neustart 2027 ist nicht zugesagt.[2]',
         'KfW-Wortlaut: „Diesen Zuschuss können Sie nicht mehr beantragen“. Mit erteilter Förderzusage bleiben die Mittel reserviert; Wiederöffnung 2027 bestätigt, Förderstart aber erst im Verlauf des Jahres 2027.[2]'),
        ('Am 26.10.2026 keine neuen Anträge wegen ausgeschöpfter Mittel; nicht als Einnahme einplanen.[2]',
         'Am 28.12.2026 keine neuen Anträge möglich (Antragstopp laut KfW); nicht als Einnahme einplanen.[2]'),
        ('Laufende Anträge werden weiter bearbeitet; erteilte Zusagen bleiben reserviert.[2]',
         'Mit erteilter Förderzusage bleiben die Bundesmittel reserviert und werden nach Nachweis ausgezahlt.[2]'),
        ('Was der Antragstopp für Ihre Planung bedeutet, wurde am 21. Dezember 2026 direkt auf der KfW-Produktseite geprüft: Die Fördermittel für Barrierereduzierung sind ausgeschöpft, neue Anträge sind nicht mehr möglich.[2]',
         'Was der Antragstopp für Ihre Planung bedeutet, wurde am 28. Dezember 2026 direkt auf der KfW-Produktseite geprüft: Neue Anträge sind derzeit nicht möglich („Diesen Zuschuss können Sie nicht mehr beantragen“). Die Wiederöffnung für 2027 ist bestätigt; der Förderstart erfolgt laut KfW aber erst im Verlauf des Jahres 2027, und die Förderbestimmungen werden derzeit angepasst.[2]'),
        ('Bereits eingereichte Anträge werden laut KfW weiter bearbeitet. Wer die Voraussetzungen erfüllt, erhält eine Zusage; mit einer erteilten Zusage ist der Zuschuss reserviert und wird nach Nachweis der Fördervoraussetzungen ausgezahlt.[2]',
         'Wer die Voraussetzungen erfüllt und eine Förderzusage erhalten hat, kann auf den dokumentierten KfW-Ablauf bauen: Die Bundesmittel sind mit der Zusage reserviert und werden nach Nachweis der Fördervoraussetzungen ausgezahlt.[2]'),
        ('Eine neue Antragstellung wäre laut KfW wieder möglich, falls 2027 erneut Bundesmittel bereitgestellt werden.[2] Das ist keine bestätigte Wiederöffnung. Planen Sie den unbewilligten Zuschuss nicht fest ein, warten Sie nicht auf Grundlage dieser Hoffnung',
         'Die KfW bestätigt die Wiederöffnung für 2027: „Antragstellung ist auch in 2027 wieder möglich“ — im Rahmen des Bundeshaushalts 2027 wurden wieder Bundesmittel bereitgestellt. Der Förderstart erfolgt aber erst im Verlauf des Jahres 2027; konkrete Konditionen sind noch nicht veröffentlicht.[2] Planen Sie den unbewilligten Zuschuss nicht fest ein, warten Sie nicht auf Grundlage dieser Aussicht'),
        ('Beim direkten Abruf am 21. Dezember 2026 lautete die KfW-Aussage: keine neuen Anträge wegen ausgeschöpfter Fördermittel. Laufende Anträge und erteilte Zusagen sind nicht vom Antragstopp betroffen; ein möglicher Neustart 2027 hängt von neuen Bundesmitteln ab.[2]',
         'Beim direkten Abruf am 28. Dezember 2026 lautete die KfW-Aussage: „Diesen Zuschuss können Sie nicht mehr beantragen“. Die Wiederöffnung für 2027 ist bestätigt, der Förderstart erfolgt laut KfW aber erst im Verlauf des Jahres 2027; mit erteilter Förderzusage bleiben die Mittel reserviert und werden nach Nachweis ausgezahlt.[2]'),
    ],
    'wanne-zur-dusche.json': [
        ('Am 21. Dezember 2026 zeigt die direkt geprüfte KfW-Seite zu 455-B einen Antragstopp wegen ausgeschöpfter Mittel. Bereits gestellte Anträge werden bearbeitet und erteilte Zusagen bleiben reserviert. Eine neue Antragstellung 2027 wäre von erneuten Bundesmitteln abhängig.[2]',
         'Am 28. Dezember 2026 zeigt die direkt geprüfte KfW-Seite zu 455-B einen Antragstopp: „Diesen Zuschuss können Sie nicht mehr beantragen“. Mit erteilter Förderzusage bleiben die Mittel reserviert und werden nach Nachweis ausgezahlt. Die Wiederöffnung für 2027 ist bestätigt, der Förderstart aber erst im Verlauf des Jahres 2027 vorgesehen.[2]'),
    ],
    'wohnumfeldverbesserung-beantragen.json': [
        ('Der Investitionszuschuss 455-B ist daneben kein verfügbarer Topf: Die KfW-Produktseite meldete bei direktem Abruf am 21. Dezember 2026, dass neue Anträge wegen ausgeschöpfter Fördermittel nicht mehr möglich sind. Bereits gestellte Anträge werden weiter bearbeitet, erteilte Zusagen bleiben reserviert; ein möglicher Neustart 2027 steht unter der Voraussetzung neuer Bundesmittel.[11]',
         'Der Investitionszuschuss 455-B ist daneben kein verfügbarer Topf: Die KfW-Produktseite meldete bei direktem Abruf am 28. Dezember 2026, dass neue Anträge derzeit nicht möglich sind („Diesen Zuschuss können Sie nicht mehr beantragen“). Die Wiederöffnung für 2027 ist bestätigt, der Förderstart aber erst im Verlauf des Jahres 2027 vorgesehen; mit erteilter Förderzusage bleiben die Mittel reserviert.[11]'),
    ],
}

# Absenz-Needles: Altwortlaute, die nach dieser Korrektur in den 7 Dateien
# nicht mehr vorkommen dürfen (Quellenbelog seit 25.12 weg / überholt).
FORBIDDEN = [
    'ausgeschöpf',
    'Laufende Anträge',
    'falls 2027 erneut Bundesmittel',
    'wäre von erneuten Bundesmitteln',
    'ein Neustart 2027 ist nicht zugesagt',
    'steht unter der Voraussetzung neuer Bundesmittel',
    'Das ist keine bestätigte Wiederöffnung',
]

total = 0
per_file = {}
for fname, pairs in EDITS.items():
    path = f'{ROOT}/{fname}'
    raw = open(path, encoding='utf-8').read()
    changed = 0
    for old, new in pairs:
        n = raw.count(old)
        if n != 1:
            print(f'ABORT  {fname}: Fragment {n}× gefunden (erwartet 1): {old[:80]!r}…')
            sys.exit(1)
        raw = raw.replace(old, new, 1)
        changed += 1
    # Validierung: JSON bleibt parsebar
    json.loads(raw)
    # Absenz-Check
    for needle in FORBIDDEN:
        if needle in raw:
            print(f'ABORT  {fname}: Altwortlaut noch vorhanden: {needle!r}')
            sys.exit(1)
    open(path, 'w', encoding='utf-8').write(raw)
    per_file[fname] = changed
    total += changed

print(f'Replacements: {total} (in {len(per_file)} Dateien)')
for k, v in per_file.items():
    print(f'  {v}  {k}')

# Positiv-Check: neue KernNeedles je Datei
MUST = {
    'bad-umbau-barrierefrei.json': ['erst im Verlauf des Jahres 2027', 'Diesen Zuschuss können Sie nicht mehr beantragen'],
    'badumbau-kosten.json': ['erst im Verlauf des Jahres 2027'],
    'bodengleiche-dusche-altbau.json': ['erst im Verlauf des Jahres 2027', 'Diesen Zuschuss können Sie nicht mehr beantragen'],
    'treppenlift-zuschuss.json': ['erst im Verlauf des Jahres 2027', 'Antragstellung ist auch in 2027 wieder möglich', 'Diesen Zuschuss können Sie nicht mehr beantragen'],
    'wanne-zur-dusche.json': ['erst im Verlauf des Jahres 2027', 'Diesen Zuschuss können Sie nicht mehr beantragen'],
    'wohnumfeldverbesserung-beantragen.json': ['erst im Verlauf des Jahres 2027', 'Diesen Zuschuss können Sie nicht mehr beantragen'],
    'treppenlift-mieten-oder-kaufen.json': [],
}
ok = True
for fname, needles in MUST.items():
    raw = open(f'{ROOT}/{fname}', encoding='utf-8').read()
    for n in needles:
        if n not in raw:
            print(f'FAIL  {fname}: Erwarteter Needle fehlt: {n!r}')
            ok = False
if not ok:
    sys.exit(1)
print('OK — Korrektur appliziert, JSON valide, Alt-Wortlaute abwesend, neue Needles vorhanden.')
