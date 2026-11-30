import subprocess, os

ROOT = '/Users/mac/agentic-business/barrierefrei-leads'
os.chdir(ROOT)
S = os.path.expanduser('~/.hermes/skills/research/grounded-citations/scripts/sources.py')
EV = 'research/hausnotruf-alarm-ablauf/evidence'

SOURCES = [
    (1, 'https://gesund.bund.de/hausnotruf', 'Gesund.bund.de (offizielles Bundesgesundheitsministerium-Portal): Hausnotruf'),
    (2, 'https://www.malteser.de/hausnotruf.html', 'Malteser (Herstellerangabe): Hausnotruf — Der Notfallknopf für Ihr Zuhause'),
    (3, 'https://www.notfallknopf.de/funktionsweise/ablauf/', 'Notfallknopf.de (Portal): Hausnotruf Ablauf im Notfall, vom Knopfdruck bis zur Hilfe'),
    (4, 'https://medivato.de/ratgeber/notrufzentrale-erklaert-was-passiert-nach-dem-knopfdruck', 'Medivato (Anbieter-Magazin): Notrufzentrale erklärt — was passiert nach dem Knopfdruck'),
    (5, 'https://provita-deutschland.de/die-hausnotruf-rettungskette/', 'Provita Deutschland (Anbieter): Die Hausnotruf-Rettungskette'),
    (6, 'https://drk-remscheid.de/hausnotruf/funktion-hausnotruf', 'DRK Kreisverband Remscheid: So funktioniert der Hausnotruf'),
    (7, 'https://www.kv-neunkirchen.drk.de/angebote/alltagshilfen/hausnotruf/hausnotruf-technik.html', 'DRK Kreisverband Neunkirchen: Hausnotruf Technik (Sicherheitsuhr)'),
    (8, 'https://katholisch.de/gesellschaft-und-politik/malteser-823-notrufe-an-weihnachten-aber-nur-79-notfaelle', 'katholisch.de (Pressebericht): Malteser — 823 Notrufe an Weihnachten, aber nur 79 Notfälle'),
    (9, 'https://impora-hausnotruf.de/woher-weiss-hausnotruf-wer-anruft', 'Impora Hausnotruf (Anbieter): Woher weiß der Hausnotruf, wer anruft?'),
    (10, 'https://www.malteser-koeln.de/news-listenansicht/news-detailansicht/news/hausnotruf-ein-knopfdruck-fuer-mehr-sicherheit-auch-fuer-angehoerige-3.html', 'Malteser Köln (Verband): Hausnotruf — Ein Knopfdruck für mehr Sicherheit'),
    (11, 'https://impora-hausnotruf.de/kann-ich-den-hausnotruf-ohne-festnetzanschluss-nutzen', 'Impora Hausnotruf (Anbieter): Kann ich den Hausnotruf ohne Festnetzanschluss nutzen? (FAQ)'),
]

for n, url, title in SOURCES:
    r = subprocess.run(['python3', S, 'add', url, '--title', title], capture_output=True, text=True)
    out = r.stdout.strip().splitlines()
    print(f'add {n}: {out[-1] if out else r.stdout} {r.stderr.strip()[:80]}')

QUOTES = {
    1: [
        'Ein Hausnotruf besteht normalerweise aus einem am Körper getragenen Alarmsender und einer festen Basis-Station zu Hause.',
        'Das Personal der Hausnotruf-Zentrale schätzt dann ein, welche Art von Hilfe benötigt wird, und organisiert diese.',
        'Dabei hat der Alarmsender eine Reichweite von bis zu 50 Metern.',
        'So kann man beispielsweise auch vom Garten oder Keller aus Hilfe rufen.',
        'Handelt es sich jedoch um einen dringlichen Notfall, wird sofort der Rettungsdienst verständigt.',
    ],
    2: [
        'Kein Problem, der Malteser Hausnotruf funktioniert auch über Mobilfunk.',
        'Damit Sie oder Ihre Angehörigen wissen, was im Notfall zu tun ist, findet eine persönliche Einweisung im Vorfeld statt.',
        'kann als Notrufarmband oder -kette getragen werden.',
    ],
    3: [
        'Nach dem Knopfdruck verbindet der Hausnotruf Sie mit einer rund um die Uhr besetzten Notrufzentrale, die die passende Hilfe organisiert.',
        'Ist ein medizinischer Notfall erkennbar, ruft die Zentrale den Rettungsdienst sofort, unabhängig vom Alarmplan.',
        'Nein, der Rettungsdienst wird nur bei einem erkennbaren medizinischen Notfall gerufen.',
        'geht die Zentrale nach dem Sprechruf von einem möglichen ernsten Notfall aus und handelt anhand der hinterlegten Daten.',
        'die Benachrichtigung folgt Ihrem Alarmplan.',
        'Der Bundesgerichtshof hat am 11. Mai 2017 (Az. III ZR 92/16) zum Hausnotruf entschieden, dass bei großer Wahrscheinlichkeit eines akuten medizinischen Notfalls der Rettungsdienst hätte gerufen werden müssen.',
        'Die meisten Alarme brauchen also keinen Rettungswagen, und der Knopf darf ohne Scheu gedrückt werden.',
    ],
    4: [
        'Bei einem klassischen Hausnotruf wird typischerweise eine Freisprechverbindung über die Basisstation aufgebaut.',
        'Ein großer Punkt ist der Zugang, wenn Sie nicht selbst öffnen können.',
        'In der Notrufzentrale wird der Alarm entgegengenommen und zugeordnet.',
    ],
    5: [
        'Der Notruf wird rund um die Uhr entgegengenommen.',
        'Die Notrufzentrale bewertet jede Situation individuell.',
        'Nicht jeder Alarm erfordert einen Rettungswagen.',
    ],
    6: [
        'werden dort Ihr Name, Ihre Adresse und Ihre hinterlegten Krankheitsdaten angezeigt.',
        'weiß die Zentrale wer den Notruf ausgelöst hat und kann umgehend die erforderlichen Hilfsmaßnahmen einleiten.',
    ],
    7: [
        'Wird die Taste nicht gedrückt, versucht die Hausnotrufzentrale telefonischen Kontakt aufzunehmen.',
        'wenn die gelbe Taste über einen bestimmten Zeitraum hinaus nicht gedrückt wird',
    ],
    8: [
        'Bundesweit sind nach Angaben des Hilfsdienstes über 120.000 Senioren Kunden des Hausnotrufs.',
        'Es gebe rund 980.000 Alarme pro Jahr, etwa 245.000 davon bei den 31.000 Kunden in Nordrhein-Westfalen.',
        'Nur bei jedem zehnten bis zwanzigsten Alarm liegt ein medizinischer Notfall vor, bei dem wir dann schnell den Rettungswagen losschicken',
        'In zwei von zehn Fällen führe ein Mitarbeiter zur Wohnung, kümmere sich vor Ort um die Menschen, zum Beispiel nach Stürzen, oder die Malteser riefen einen Nachbarn an.',
    ],
    9: [
        'Dort erscheint automatisch das hinterlegte Profil mit allen relevanten Informationen.',
        'Die Identifikation erfolgt innerhalb von Sekunden – ganz ohne Rückfragen.',
    ],
    10: [
        'informieren telefonisch die hinterlegten Kontaktpersonen oder fahren mit dem Bereitschaftsdienst persönlich vorbei.',
        'Sofern es nötig ist, alarmiert die Notrufzentrale natürlich auch direkt den Rettungsdienst.',
    ],
    11: [
        'Die Notrufzentrale nimmt sofort Kontakt auf und klärt die Situation ohne Folgen – Sicherheit geht vor.',
    ],
}

FILES = {1: 'gesund-bund', 2: 'malteser', 3: 'notfallknopf-ablauf', 4: 'medivato', 5: 'provita',
         6: 'drk-remscheid', 7: 'drk-neunkirchen', 8: 'katholisch', 9: 'impora', 10: 'malteser-koeln',
         11: 'impora-fehlalarm'}

fails = []
for n, quotes in QUOTES.items():
    for q in quotes:
        r = subprocess.run(['python3', S, 'quote', str(n), '--text', q, '--from', f'{EV}/{FILES[n]}.txt'],
                           capture_output=True, text=True)
        ok = r.returncode == 0
        if not ok:
            fails.append((n, q[:60], (r.stdout + r.stderr).strip()[:150]))
        print(f'quote {n}: {"OK" if ok else "FAIL"} — {q[:55]}...')

print('\nFAILURES:', len(fails))
for f in fails:
    print(f)
