import json, pathlib, re, sys

RESULTS = []

def rep(path, old, new, expect=1):
    p = pathlib.Path(path)
    s = p.read_text(encoding='utf-8')
    n = s.count(old)
    if n != expect:
        RESULTS.append((path, old[:60], f'MISS count={n}', ''))
        return False
    s = s.replace(old, new)
    p.write_text(s, encoding='utf-8')
    RESULTS.append((path, old[:60], 'OK', new[:60]))
    return True

def bump_source(path, url_frag, checked_at, title_new=None):
    """Bump checked_at (und optional Titel) der Quelle mit url_frag in einer content-ready-Datei."""
    p = pathlib.Path(path); s = p.read_text(encoding='utf-8')
    i = s.find(url_frag)
    if i < 0:
        RESULTS.append((path, f'src {url_frag[:40]}', 'MISS no-url', '')); return
    # zugehöriges Objekt rückwärts zum beginnenden { suchen
    obj_start = s.rfind('{', 0, i)
    obj_end = s.find('}', i)
    obj = s[obj_start:obj_end+1]
    new_obj = re.sub(r'"checked_at":\s*"[^"]*"', f'"checked_at": "{checked_at}"', obj)
    if title_new and '"title"' in obj:
        new_obj = re.sub(r'"title":\s*"[^"]*"', f'"title": "{title_new}"', new_obj)
    if new_obj != obj:
        s = s[:obj_start] + new_obj + s[obj_end+1:]
        p.write_text(s, encoding='utf-8')
        RESULTS.append((path, f'src {url_frag[:40]}', 'OK', f'checked_at={checked_at}' + (' +title' if title_new else '')))
    else:
        RESULTS.append((path, f'src {url_frag[:40]}', 'NOCHANGE(already)', ''))

def bump_region_source(path, url_frag, checked_at):
    p = pathlib.Path(path); s = p.read_text(encoding='utf-8')
    i = s.find(url_frag)
    if i < 0:
        RESULTS.append((path, f'rsrc {url_frag[:40]}', 'MISS no-url', '')); return
    obj_start = s.rfind('{', 0, i); obj_end = s.find('}', i)
    obj = s[obj_start:obj_end+1]
    new_obj = re.sub(r'"checked_at":\s*"[^"]*"', f'"checked_at": "{checked_at}"', obj)
    if new_obj != obj:
        s = s[:obj_start] + new_obj + s[obj_end+1:]
        p.write_text(s, encoding='utf-8')
        RESULTS.append((path, f'rsrc {url_frag[:40]}', 'OK', checked_at))
    else:
        RESULTS.append((path, f'rsrc {url_frag[:40]}', 'NOCHANGE(already)', ''))

CR = 'content-ready/'; DA = 'data/'

# ============ A. PNOG-FLIP ============
rep(CR+'treppenlift-foerderung-ohne-pflegegrad.json',
 'wie sich die Leistungsregeln zum 1. Januar 2027 konkret ändern, beschreiben die pflegebezogenen Ratgeber, sobald das Gesetz in Kraft getreten ist.',
 'wie sich die Leistungsregeln zum 1. Januar 2027 konkret geändert haben, beschreiben die pflegebezogenen Ratgeber zum Überbrückungsbetrag, zur Verhinderungspflege und zur Hausnotruf-Kostenübernahme.')

f = CR+'ueberbrueckungsbetrag-pflegekasse.json'
rep(f, 'Ab dem 1. Januar 2027 ersetzt der Überbrückungsbetrag den Gemeinsamen Jahresbetrag der Pflegekasse. Pflegebedürftige der Pflegegrade 2 bis 5, die zu Hause gepflegt werden, haben dann Anspruch auf einen Gesamtleistungsbetrag von bis zu 3.539 Euro je Kalenderjahr',
        'Seit dem 1. Januar 2027 ersetzt der Überbrückungsbetrag den Gemeinsamen Jahresbetrag der Pflegekasse. Pflegebedürftige der Pflegegrade 2 bis 5, die zu Hause gepflegt werden, haben Anspruch auf einen Gesamtleistungsbetrag von bis zu 3.539 Euro je Kalenderjahr')
rep(f, 'Rechtsstand: Das Gesetz ist beschlossen (Bundestag 11. Dezember 2026, Bundesrat 18. Dezember 2026 ohne Vermittlungsantrag); die amtliche Verkündung im Bundesgesetzblatt stand bei unserer Prüfung am 22. Dezember 2026 noch aus.[1][2]',
        'Rechtsstand: Das Gesetz ist beschlossen (Bundestag 11. Dezember 2026, Bundesrat 18. Dezember 2026 ohne Vermittlungsantrag) und am 30. Dezember 2026 im BGBl. 2026 I Nr. 438 verkündet worden; die wesentlichen Änderungen gelten seit dem 1. Januar 2027.[1][2][8]')
rep(f, 'Der Überbrückungsbetrag tritt am 1. Januar 2027 in Kraft und ersetzt den heutigen Gemeinsamen Jahresbetrag (§ 42a SGB XI), der Verhinderungspflege und Kurzzeitpflege bisher aus einem gemeinsamen Topf von ebenfalls bis zu 3.539 Euro finanziert.[1][5]',
        'Der Überbrückungsbetrag ist zum 1. Januar 2027 in Kraft getreten (BGBl. 2026 I Nr. 438) und ersetzt den Gemeinsamen Jahresbetrag (§ 42a SGB XI Alt-Fassung), der Verhinderungspflege und Kurzzeitpflege bis zum 31. Dezember 2026 aus einem gemeinsamen Topf von ebenfalls bis zu 3.539 Euro finanzierte.[1][5]')
rep(f, 'Heute gilt der Gemeinsame Jahresbetrag nach § 42a: „',
        'Bis zum 31. Dezember 2026 galt der Gemeinsame Jahresbetrag nach § 42a: „')
rep(f, 'Der Entlastungsbetrag wird ab 2027 neu geregelt (393 Euro je Kalendervierteljahr, nur Pflegegrade 2 bis 5), und Bestandsberechtigte',
        'Der Entlastungsbetrag ist ab 2027 neu geregelt (393 Euro je Kalendervierteljahr, nur Pflegegrade 2 bis 5), und Bestandsberechtigte')
rep(f, 'Die Topf-Höhe ist es nicht: bis zu 3.539 Euro je Kalenderjahr entsprechen dem heutigen Gemeinsamen Jahresbetrag.[5]',
        'Die Topf-Höhe ist es nicht: bis zu 3.539 Euro je Kalenderjahr entsprechen dem früheren Gemeinsamen Jahresbetrag.[5]')
rep(f, 'Die Struktur tritt am 1. Januar 2027 in Kraft; das Gesetz nennt das Datum im Artikel 15:',
        'Die Struktur ist am 1. Januar 2027 in Kraft getreten (verkündet im BGBl. 2026 I Nr. 438 vom 30. Dezember 2026);[8] das Gesetz nennt das Datum im Artikel 15:')
rep(f, 'Der Betrag ist je Kalenderjahr bemessen, wie der heutige Gemeinsame Jahresbetrag auch.[5]',
        'Der Betrag ist je Kalenderjahr bemessen, wie der frühere Gemeinsame Jahresbetrag auch.[5]')
# neue Quelle [8] BGBl-438 ans Ende des sources-Arrays
p = pathlib.Path(f); s = p.read_text(encoding='utf-8')
anchor = '"title": "Deutscher Bundestag: Drucksache 21/9687'
pos = s.rfind(anchor)
if pos >= 0:
    close = s.find(']', pos)
    new_src = ', { "title": "BGBl. 2026 I Nr. 438 vom 30.12.2026 – Pflegeneuordnungsgesetz (Gesetz vom 22.12.2026), Regelungstext-PDF recht.bund.de (abgerufen 31.12.2026; am 01.01.2027 WAF-403, md5-identisch zum 31.12-Abruf belegt)", "url": "https://recht.bund.de/bgbl/1/2026/438/regelungstext.pdf", "checked_at": "2026-12-31" }'
    s = s[:close] + new_src + s[close:]
    p.write_text(s, encoding='utf-8')
    RESULTS.append((f, 'source[8] BGBl-438', 'OK', 'appended'))
else:
    RESULTS.append((f, 'source[8] BGBl-438', 'MISS anchor', ''))
# §39-Quelle (alte Fassung) um-etikettieren
bump_source(f, 'sgb_11/__39.html', '2026-12-22', 'gesetze-im-internet.de: § 39 SGB XI (Fassung bis 31.12.2026: Verhinderungspflege) (geprüft 22.12.2026)')

f = CR+'verhinderungspflege-tagespflege-ueberblick.json'
rep(f, 'Was sich zum 1. Januar 2027 ändert – und was heute gilt', 'Was sich zum 1. Januar 2027 geändert hat')
rep(f, 'die wesentlichen Änderungen treten zum 1. Januar 2027 in Kraft.[12][13][14] Danach entfällt der Gemeinsame Jahresbetrag. An seine Stelle tr',
        'die wesentlichen Änderungen sind zum 1. Januar 2027 in Kraft getreten.[12][13][14] Seit dem 1. Januar 2027 entfällt der Gemeinsame Jahresbetrag. An seine Stelle tr')
rep(f, 'Ab 1. Januar 2027 wird der Entlastungsbetrag auf bis zu 393 Euro je Kalendervierteljahr für Pflegegrad 2 bis 5 umgestellt; wer am 31. Dezember 2026 bereits Pflegegrad 1 eingestuft war, kann ihn bis zum 30. Juni 2028 weiter nutzen.[13]',
        'Seit dem 1. Januar 2027 ist der Entlastungsbetrag auf bis zu 393 Euro je Kalendervierteljahr für Pflegegrad 2 bis 5 umgestellt; wer am 31. Dezember 2026 bereits Pflegegrad 1 eingestuft war, kann ihn bis zum 30. Juni 2028 weiter nutzen.[13]')
bump_source(f, 'sgb_11/__39.html', '2027-01-01', '§ 39 SGB XI (gesetze-im-internet.de; bis 31.12.2026 Verhinderungspflege, ab 01.01.2027 Überbrückungsbetrag)')
bump_source(f, 'sgb_11/__45b.html', '2027-01-01')

f = CR+'hausnotruf-uebernahme-pflegekasse.json'
rep(f, 'Nicht zu verwechseln ist der Basistarif-Zuschuss mit dem Entlastungsbetrag nach § 45b SGB XI: Bis zum 31. Dezember 2026 beträgt er bis zu 131 Euro monatlich und steht allen Pflegebedürftigen in häuslicher Pflege zu.',
        'Nicht zu verwechseln ist der Basistarif-Zuschuss mit dem Entlastungsbetrag nach § 45b SGB XI: Bis zum 31. Dezember 2026 betrug er bis zu 131 Euro monatlich und stand allen Pflegebedürftigen in häuslicher Pflege zu; seit dem 1. Januar 2027 richtet sich der Entlastungsbetrag (bis zu 393 Euro je Kalendervierteljahr) nur an Pflegegrade 2 bis 5, Pflegegrad 1 kann ihn nur über die Übergangsregel bis zum 30. Juni 2028 weiter nutzen.')
rep(f, 'weder in der geltenden noch in der künftigen Fassung', 'weder in der alten noch in der neuen Fassung')
bump_source(f, 'sgb_11/__45b.html', '2027-01-01')

# ============ B. §61-KLASSE ============
f = CR+'hilfsmittel-dusch-wc-uebernahme.json'
rep(f, 'zahlen Volljährige eine Zuzahlung von 10 Prozent – mindestens 5, höchstens 10 Euro.[3][6] Zum 1. Januar 2027 hebt das GKV-Beitragssatzstabilisierungsgesetz (BGBl. 2026 I Nr. 228) beide Beträge an: dann mindestens 7,50 und höchstens 15 Euro.[9]',
        'zahlen Volljährige eine Zuzahlung von 10 Prozent – seit dem 1. Januar 2027 mindestens 7,50, höchstens 15 Euro.[3][6][9] Die Erhöhung stammt aus dem GKV-Beitragssatzstabilisierungsgesetz (BGBl. 2026 I Nr. 228); bis zum 31. Dezember 2026 galten mindestens 5 und höchstens 10 Euro.')
rep(f, 'Dann ist der Aufsatz eine Sachleistung; Volljährige zahlen 10 Prozent, mindestens 5, höchstens 10 Euro an der Abgabestelle.[3][6] Ab dem 1. Januar 2027: mindestens 7,50, höchstens 15 Euro.[9]',
        'Dann ist der Aufsatz eine Sachleistung; Volljährige zahlen 10 Prozent, seit dem 1. Januar 2027 mindestens 7,50, höchstens 15 Euro an der Abgabestelle.[3][6][9]')
rep(f, 'An der Abgabestelle zahlen Volljährige 10 Prozent des Abgabepreises – mindestens 5, höchstens 10 Euro; nie mehr als die Kosten des Produkts.[3][6] Ab dem 1. Januar 2027 gelten mindestens 7,50 und höchstens 15 Euro.[9] Wählen Sie',
        'An der Abgabestelle zahlen Volljährige 10 Prozent des Abgabepreises – seit dem 1. Januar 2027 mindestens 7,50 und höchstens 15 Euro; nie mehr als die Kosten des Produkts.[3][6][9] Wählen Sie')
rep(f, 'Sachleistung; Zuzahlung 10 %, min. 5 €, max. 10 € (ab 2027: 7,50 €/15 €)[3][6][9]',
        'Sachleistung; Zuzahlung 10 %, min. 7,50 €, max. 15 € (bis 2026: min. 5 €, max. 10 €)[3][6][9]')
bump_source(f, 'sgb_5/__61.html', '2027-01-01', '§ 61 SGB V – Zuzahlungen, Neufassung seit 1. Januar 2027: 10 Prozent, mindestens 7,50 Euro, höchstens 15 Euro (gesetze-im-internet.de)')

f = CR+'wc-hoeher-setzen.json'
rep(f, 'ist sie ein Hilfsmittel der Krankenkasse, Sie zahlen 10 Prozent Zuzahlung, mindestens 5 Euro, höchstens 10 Euro.[3][9]',
        'ist sie ein Hilfsmittel der Krankenkasse, Sie zahlen 10 Prozent Zuzahlung, seit dem 1. Januar 2027 mindestens 7,50 Euro, höchstens 15 Euro (bis Ende 2026: mindestens 5, höchstens 10).[3][9]')
rep(f, 'und der lautet aktuell: 10 vom Hundert des Abgabepreises, mindestens 5 Euro, höchstens 10 Euro — jeweils nicht mehr als die Kosten des Mittels.[3] Die Kassenseite der BARMER bestätigt die Werte für Toilettenhilfen und nennt die Befreiungsmöglichkeit.[9]',
        'und der lautet seit dem 1. Januar 2027: 10 vom Hundert des Abgabepreises, mindestens 7,50 Euro, höchstens 15 Euro — jeweils nicht mehr als die Kosten des Mittels.[3] Die Kassenseite der BARMER bestätigt die Zuzahlung und nennt die Befreiungsmöglichkeit; bis zum 31. Dezember 2026 galten 5 und 10 Euro.[9]')
rep(f, 'Der Weg führt über Arzt und Rezept; die Zuzahlung beträgt 10 Prozent, mindestens 5, höchstens 10 Euro.[3][7][9]',
        'Der Weg führt über Arzt und Rezept; die Zuzahlung beträgt 10 Prozent, seit dem 1. Januar 2027 mindestens 7,50, höchstens 15 Euro.[3][7][9]')
rep(f, 'Nach § 61 Satz 1 SGB V betragen Zuzahlungen 10 vom Hundert des Abgabepreises, mindestens 5 Euro und höchstens 10 Euro, jeweils nicht mehr als die Kosten des Mittels;[3]',
        'Nach § 61 Satz 1 SGB V (Neufassung seit dem 1. Januar 2027) betragen Zuzahlungen 10 vom Hundert des Abgabepreises, mindestens 7,50 Euro und höchstens 15 Euro, jeweils nicht mehr als die Kosten des Mittels;[3]')
bump_source(f, 'sgb_5/__61.html', '2027-01-01', '§ 61 SGB V – Zuzahlungen, Neufassung seit 1. Januar 2027: 10 Prozent, mindestens 7,50 Euro, höchstens 15 Euro (gesetze-im-internet.de)')

f = CR+'rollator-versicherung-haftpflicht.json'
rep(f, 'An der Beschaffung beteiligen Sie sich mit einer Zuzahlung von 10 Prozent des Abgabepreises, „mindestens jedoch 5 Euro und höchstens 10 Euro“.[7]',
        'An der Beschaffung beteiligen Sie sich mit einer Zuzahlung von 10 Prozent des Abgabepreises, „mindestens jedoch 7,50 Euro und höchstens 15 Euro“.[7]')
rep(f, 'Für 2027 ändert sich das: Das GKV-Beitragssatzstabilisierungsgesetz (BGBl. 2026 I Nr. 228) ersetzt § 61 SGB V. Dann betragen Zuzahlungen „mindestens jedoch 7,50 Euro und höchstens 15 Euro“, und die betreffenden Änderungen „treten am 1. Januar 2027 in Kraft“.[8] Für Versorgungen im Jahr 2026 bleiben die 5 bis 10 Euro maßgeblich.[7][8]',
        'Seit dem 1. Januar 2027 gilt das: Das GKV-Beitragssatzstabilisierungsgesetz (BGBl. 2026 I Nr. 228) hat § 61 SGB V neu gefasst. Zuzahlungen betragen „mindestens jedoch 7,50 Euro und höchstens 15 Euro“, die betreffenden Änderungen „treten am 1. Januar 2027 in Kraft“.[8] Für Versorgungen im Jahr 2026 galten die 5 bis 10 Euro.[7][8]')
bump_source(f, 'sgb_5/__61.html', '2027-01-01', '§ 61 SGB V – Zuzahlungen, Neufassung seit 1. Januar 2027: 10 Prozent, mindestens 7,50 Euro, höchstens 15 Euro (gesetze-im-internet.de)')

f = CR+'rollator-auswahl-passform-kosten.json'
rep(f, 'mindestens 5 Euro und höchstens 10 Euro – jeweils nicht mehr als die Kosten des Mittels.[3] Ab dem 1. Januar 2027 gilt mindestens 7,50 und höchstens 15 Euro.[3][11]',
        'seit dem 1. Januar 2027 mindestens 7,50 Euro und höchstens 15 Euro – jeweils nicht mehr als die Kosten des Mittels.[3][11] Bis zum 31. Dezember 2026 galten mindestens 5 und höchstens 10 Euro.[3]')
rep(f, 'Bei Volljährigen beträgt die Zuzahlung 10 Prozent, mindestens 5 Euro, höchstens 10 Euro – nicht mehr als die Kosten des Mittels.[3] Ab 1. Januar 2027: mindestens 7,50, höchstens 15 Euro.[11]',
        'Bei Volljährigen beträgt die Zuzahlung 10 Prozent, seit dem 1. Januar 2027 mindestens 7,50, höchstens 15 Euro – nicht mehr als die Kosten des Mittels.[3][11]')
bump_source(f, 'sgb_5/__61.html', '2027-01-01', '§ 61 SGB V – Zuzahlungen, Neufassung seit 1. Januar 2027: 10 Prozent, mindestens 7,50 Euro, höchstens 15 Euro (gesetze-im-internet.de)')

f = CR+'hilfsmittel-pflegekasse-uebernahme.json'
rep(f, 'deren Zuzahlung liegt bei 10 Prozent, mindestens 5 und höchstens 10 Euro; ab dem 1. Januar 2027 gilt die Neufassung des § 61 SGB V (GKV-Beitragssatzstabilisierungsgesetz), dann mindestens 7,50 und höchstens 15 Euro.[4][9][11]',
        'deren Zuzahlung liegt bei 10 Prozent – seit dem 1. Januar 2027 mindestens 7,50 und höchstens 15 Euro (Neufassung des § 61 SGB V durch das GKV-Beitragssatzstabilisierungsgesetz); bis zum 31. Dezember 2026 galten mindestens 5 und höchstens 10 Euro.[4][9][11]')
bump_source(f, 'sgb_5/__61.html', '2027-01-01', '§ 61 SGB V – Zuzahlungen, Neufassung seit 1. Januar 2027: 10 Prozent, mindestens 7,50 Euro, höchstens 15 Euro (gesetze-im-internet.de)')

# ============ C. KfW-455-B-SWEEP ============
A_NEW = 'Die Wiederöffnung ist bestätigt: „Antragstellung ist auch in 2027 wieder möglich“, die Förderung startet aber „erst im Verlauf des Jahres 2027“; konkrete Konditionen und Beträge standen bei unserer Prüfung am 1. Januar 2027 noch nicht auf der Produktseite.'
A_OLD = 'Für eine Wiederaufnahme gilt die Bedingung: „Sollten im Jahr 2027 erneut Bundesmittel für barrierereduzierende Maßnahmen bereitgestellt werden, wird eine Antragstellung wieder möglich sein.“'
for r in ['baden-wuerttemberg','brandenburg','hamburg','hessen','mecklenburg-vorpommern','niedersachsen','saarland']:
    rep(DA+f'region-{r}.json', A_OLD, A_NEW)
for r in ['bayern','nrw']:
    rep(DA+f'region-{r}.json',
        'Für 2027 bleibt es offen: Sollten erneut Bundesmittel bereitgestellt werden, „wird eine Antragstellung wieder möglich sein“.', A_NEW)
# D-Klasse Intro-Ergänzung (9 Dateien, ohne Brandenburg)
for r in ['baden-wuerttemberg','bayern','hamburg','hessen','mecklenburg-vorpommern','niedersachsen','nrw','saarland','sachsen']:
    rep(DA+f'region-{r}.json',
        'die KfW, deren Zuschuss für Barrierereduzierung 2026 ausgeschöpft ist. Diese Seite ordnet die vier Wege für',
        'die KfW, deren Zuschuss für Barrierereduzierung 2026 ausgeschöpft ist (Wiederöffnung 2027 bestätigt, Förderstart im Jahresverlauf). Diese Seite ordnet die vier Wege für')
# C-Klasse Sachsen: alte Stopp-Begründung → live-Belegter Stopp + Wiederöffnung
s_path = DA+'region-sachsen.json'; s = pathlib.Path(s_path).read_text(encoding='utf-8')
m = re.search(r'In der hohen Nachfrage sind die Fördermittel für Maßnahmen zur Barrierereduzierung bereits ausgeschöpft\. Ab sofort können Sie daher keine Anträge mehr im Produkt [^”]{0,160}', s)
if m:
    old_c = m.group(0)
    new_c = 'Die KfW schreibt auf der Produktseite: „Diesen Zuschuss können Sie nicht mehr beantragen.“ Die Wiederöffnung für 2027 ist bestätigt („Antragstellung ist auch in 2027 wieder möglich“), der Förderstart erfolgt aber „erst im Verlauf des Jahres 2027“; konkrete Konditionen standen bei unserer Prüfung am 1. Januar 2027 noch nicht auf der Produktseite.'
    s2 = s.replace(old_c, new_c, 1)
    pathlib.Path(s_path).write_text(s2, encoding='utf-8')
    RESULTS.append((s_path, 'C-Klasse Stopp', 'OK', old_c[:50]))
else:
    # Diagnose-Ausgabe: alle ausgeschöpft-Kontexte in sachsen
    print('SACHSEN-C-MISS; ausgeschöpft-Kontexte:')
    for mm in re.finditer('ausgeschöpft', s):
        i = mm.start(); print('   …'+s[max(0,i-200):i+260].replace('\\n',' ')+'…')
    RESULTS.append((s_path, 'C-Klasse Stopp', 'MISS (siehe Kontexte oben)', ''))
# KfW-455-B-Quellen: checked_at auf 2027-01-01
for r in ['baden-wuerttemberg','bayern','brandenburg','hamburg','hessen','mecklenburg-vorpommern','niedersachsen','nrw','saarland','sachsen']:
    bump_region_source(DA+f'region-{r}.json', 'Altersgerecht-Umbauen-Investitionszuschuss', '2027-01-01')
# E-Klasse data/content.json
rep('data/content.json',
    'Eine Wiederöffnung hängt an neuen Bundesmitteln — dieser Monitor prüft den Status wöchentlich.',
    'Die Wiederöffnung 2027 ist bestätigt (KfW-Produktseite); der Förderstart erfolgt erst im Verlauf des Jahres — dieser Monitor prüft den Status wöchentlich.')
rep('data/content.json',
    'ACHTUNG: Der frühere KfW-Zuschuss 455-B ist seit 31.07.2026 für neue Anträge geschlossen (Mittel ausgeschöpft). Wer dir heute noch KfW-Zuschüsse verspricht, arbeitet mit alten Informationen.',
    'ACHTUNG: Der frühere KfW-Zuschuss 455-B ist seit 31.07.2026 für neue Anträge geschlossen (Mittel ausgeschöpft); die Wiederöffnung für 2027 ist bestätigt, der Förderstart aber erst im Verlauf des Jahres. Wer dir heute noch KfW-Zuschüsse verspricht, arbeitet mit alten Informationen.')

# ============ D. MV-RL-REFRESH ============
f = DA+'region-mecklenburg-vorpommern.json'
rep(f, 'das Programm hat also ein datiertes Geltungsjahr, und die Weiterführung über 2026 hinaus ist zum Prüfstand (27.11.2026) nicht amtlich dokumentiert.',
        'das Programm hat also ein datiertes Geltungsjahr, das am 31. Dezember 2026 geendet hat; eine Verlängerung oder Nachfolge war bei unserem Direktabruf am 1. Januar 2027 (Richtlinie-Lesefassung unverändert, Produktseite ohne 2027-Hinweis) nicht amtlich dokumentiert.')
rep(f, 'Eine amtliche Verlängerungs- oder Nachfolge-Regelung war zum Prüfstand am 27.11.2026 nicht dokumentiert. Das Programm ist also nicht dauerhaft zugesagt:',
        'Eine amtliche Verlängerungs- oder Nachfolge-Regelung war zum Direktabruf am 1. Januar 2027 nicht dokumentiert; die Richtlinie ist mit Ablauf des 31. Dezember 2026 außer Kraft. Das Programm ist also nicht dauerhaft zugesagt:')
p = pathlib.Path(f); s = p.read_text(encoding='utf-8')
n = s.count('via Internet-Archive-Snapshot 09.11.2026, Abruf 27.11.2026)')
s = s.replace('via Internet-Archive-Snapshot 09.11.2026, Abruf 27.11.2026)', 'Direktabruf 1. Januar 2027)')
s = s.replace('die LFI-Dokumente über gesicherte Internet-Archive-Snapshots vom 08./09.11.2026, weil die Förderbank-Seite automatisierte Abrufe blockiert', 'Direktabrufe der LFI-Dokumente am 1. Januar 2027')
s = s.replace('die LFI-Dokumente über Internet-Archive-Snapshots vom 08./09.11.2026, weil die Förderbank-Seite automatisierte Abrufe blockiert', 'Direktabrufe der LFI-Dokumente am 1. Januar 2027')
p.write_text(s, encoding='utf-8')
RESULTS.append((f, 'Archive-Labels', 'OK', f'{n} Label-Instanzen umgeschrieben'))
bump_region_source(f, 'lfi-mv.de/foerderfinder/personenaufzuege-und-lifte-barrierearmes-wohnen', '2027-01-01')
bump_region_source(f, 'lesefassung-richtlinie-inkl-aenderungserlasse.pdf', '2027-01-01')

# ============ VALIDIERUNG ============
print('=== REPLACEMENTS ===')
ok = sum(1 for r in RESULTS if r[2].startswith('OK') or r[2].startswith('NOCHANGE'))
for path, old, status, new in RESULTS:
    flag = 'PASS' if (status.startswith('OK') or status.startswith('NOCHANGE')) else 'FAIL'
    print(f'{flag} | {path} | {old[:52]}… → {status}')
print(f'--- {ok}/{len(RESULTS)} ok ---')

files = set(r[0] for r in RESULTS)
for fp in sorted(files):
    try:
        json.loads(pathlib.Path(fp).read_text(encoding='utf-8'))
        print('JSON-VALID:', fp)
    except Exception as e:
        print('JSON-ERROR:', fp, e)

# Rest-Scan: alte Formulierungen sitewide
print('=== REST-SCAN (erwartet 0) ===')
allfiles = list(pathlib.Path('content-ready').glob('*.json')) + list(pathlib.Path('data').glob('*.json'))
for pat in ['sobald das Gesetz in Kraft','Für eine Wiederaufnahme gilt die Bedingung','bleibt es offen: Sollten','Was sich zum 1. Januar 2027 ändert','mindestens 5, höchstens 10 Euro','mindestens 5 Euro, höchstens 10 Euro','mindestens 5 und höchstens 10 Euro;','beträgt er bis zu 131 Euro monatlich','Sollten im Jahr 2027 erneut Bundesmittel']:
    c = 0; where = []
    for fp in allfiles:
        s = fp.read_text(encoding='utf-8'); k = s.count(pat)
        if k: c += k; where.append(f'{fp.name}×{k}')
    print(f'  [{c}] {pat}  {", ".join(where[:6])}')
