import re, pathlib
d = pathlib.Path(__file__).parent
def txt(name):
    t = (d/f'{name}.txt').read_text(errors='ignore')
    return re.sub(r'\s+', ' ', t)

CHECKS = {
 'ntv-dpa': [
  'Wenn sie drücken und wir nichts hören, kommt immer jemand',
  'Ziel sei, möglichst jeden Alarm innerhalb von 30 Sekunden anzunehmen',
  'Die DRK-Vorgabe liege bei 90 Prozent',
  'mehr als 94 Prozent der Alarmmeldungen innerhalb dieser Zeit entgegenzunehmen',
  'Bei 80 Prozent Fehlalarm, Probealarm sind wir schon',
  'beim Anziehen eines Pullovers oder wenn eine Notrufkette beim Vorbeugen gegen den Körper gedrückt werde',
  'Wir sind weder der Rettungsdienst noch ist der Rettungsdienst ein Fahrdienst',
  'nutzten 2024 mehr als 1,2 Millionen Menschen in Deutschland einen Hausnotruf',
  'Täglich gingen etwa 11.000 Rufe ein, aus denen rund 3.600 Einsätze vor Ort entstünden',
  'Rund 350 Alarmmeldungen aus Sachsen',
  'Wir fragen zum Schluss eigentlich klassisch das ab, was auch jede Leitstelle abfragen würde, wenn man die 112 anruft',
  'Manchmal brauche jemand lediglich Unterstützung, um wieder in seinen Sessel zu gelangen',
 ],
 'bv-ablauf': [
  'Das Drücken des Notrufknopfs löst eine vorab mit dem Hausnotruf-Nutzer abgestimmte Alarmkette aus',
  'An erster Stelle steht die Entgegennahme des Notrufs',
  'indem Angehörige, Nachbarn, der Pflegedienst oder Rettungsdienst verständigt werden',
  'Der Mitarbeiter in der Notrufzentrale sieht auf seinem Bildschirm mit dem eingehenden Anruf die hinterlegten Daten',
  'Da die Nutzerin über Schmerzen klagt, alarmiert der Mitarbeiter den Rettungsdienst',
 ],
 'malteser-faq': [
  'Sollte einmal im Notfall nach Auslösen des Alarms der Sprechkontakt nicht zustande kommen, alarmiert unsere Notrufzentrale in jedem Fall den Bereitschafts- oder Rettungsdienst',
  'Der Sprechkontakt mit der Notrufzentrale der Malteser funktioniert über den eingebauten Lautsprecher und ein empfindliches Mikrofon in der Basisstation',
  'ist so eine Verständigung mit unserer Notrufzentrale auch aus angrenzenden Räumen möglich',
  'Im medizinischen Notfall alarmieren wir umgehend den Rettungsdienst für Sie',
  'Die Hausnotrufzentrale kann jede Art von Rettungskräften, also auch Feuerwehr und Polizei, alarmieren',
  '24 oder 12 Stunden lang nicht über die Tagestaste melden, löst Ihr Gerät automatisch einen Alarm aus',
  'löst Ihr Gerät automatisch einen Alarm aus und wir versuchen umgehend Kontakt zu Ihnen aufzunehmen',
 ],
 'gesundbund': [
  'Durch Testrufe lässt sich üben, wie ein Notruf ausgelöst wird',
  'Das gibt Sicherheit für den Ernstfall',
  'dass man versehentlich einen Notruf auslöst. Das ist kein Problem',
  'wird im Gespräch mit der Mitarbeiterin oder dem Mitarbeiter der Hausnotruf-Zentrale geklärt',
  'Die Mitarbeitenden der Hausnotruf-Zentrale sehen trotzdem, wer den Alarm ausgelöst hat und organisieren die notwendige Hilfe',
  'Hausnotruf ohne Zentrale',
  'kann es jedoch in Notsituationen zu unnötigen Verzögerungen kommen',
 ],
 'sievers': [
  'Der Maßnahmenplan legt fest, was nach einem ausgelösten Notruf passiert',
  'Soll bei fehlendem Sprechkontakt zunächst versucht werden, die teilnehmende Person telefonisch zu erreichen',
  'Er ersetzt nicht die individuelle Einschätzung der Situation durch die Fachkraft in der Notrufzentrale',
  'Was ist passiert',
  'Sind Sie verletzt',
  'Die Angabe zum Krankheitsbild ist freiwillig',
  'Ob und wie ein hinterlegter Schlüssel genutzt wird, richtet sich nach dem vereinbarten Ablauf und der konkreten Situation',
 ],
 'medivato': [
  'Ein Hausnotruf ersetzt nicht die Notrufnummer 112',
  'per Knopfdruck am Funkarmband / Notrufgerät / an der Basisstation',
  'automatisch durch eine Sturzerkennung',
  'lieber einmal zu früh als zu spät',
 ],
 'vz': [
  '24-Stunden-Erreichbarkeit der Notrufzentrale',
  'Bereitstellung des Geräts',
 ],
 'bgh-nwb': [
  'grober Verkennung eines akuten medizinischen Notfalls',
  'Umkehr der Beweislast',
  'Hausnotruf',
 ],
 'bgh-dejure': [
  'grober Verkennung',
  'Beweislast',
 ],
 'bgh-stange': [
  'grober Verkennung eines akuten medizinischen Notfalls',
  'Umkehr der Beweislast',
  'Hausnotrufvertrag',
 ],
}
fails = 0
for name, needles in CHECKS.items():
    t = txt(name)
    print(f'--- {name}')
    for n in needles:
        ok = n.lower() in t.lower()
        print((' OK ' if ok else 'FAIL'), n[:80])
        if not ok:
            fails += 1
            # show nearest context
            i = t.lower().find(n[:25].lower())
            print('    ctx:', t[max(0,i-60):i+140][:200] if i>=0 else '(needle head not found)')
print('TOTAL FAILS:', fails)
