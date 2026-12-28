#!/usr/bin/env python3
"""Förder-Prüflauf 28.12.2026: asserted jede im Live-Content zitierte Kernzahl
im heute (28.12.2026) abgerufenen Originaltext.

Assertionssatz identisch zum 21.12-Lauf (53 Assertionen: §40 ×15, 455-B ×7,
159 ×11, BMG ×4+2.090+Zins, NRW ×3, StMB ×3, §35a ×5, DRV ×4) — nur die
Evidence-Namen/Datumsangaben wurden auf 28.12 umgestellt, damit die Deltas
direkt vergleichbar bleiben. Neu: INFO-Druck des 455-B-„2027"-Kontexts mit
Fall-a-Needles („wieder möglich", „erneut Bundesmittel") — der 25.12-Readback
(Fall a) muss sich heute reproduzieren lassen, damit die Ready-to-Fire-Einheit
vom 01.01. auf einem aktuellen Signal steht.

Quellen (Evidence: research/evidence/foerder-281226-*.html):
 - gesetze-im-internet.de/sgb_11/__40.html  (ISO-8859-1, Entities, geschützte Leerzeichen)
 - gesetze-im-internet.de/estg/__35a.html   (ISO-8859-1)
 - kfw.de 455-B / 159 (UTF-8, &shy;-Entities → unescape VOR U+00AD-Strip)
 - bundesgesundheitsministerium.de zuschuesse-zur-wohnungsanpassung
 - nrwbank.de barrierefrei-umbauen
 - stmb.bayern.de barrierefreieswohnen
 - deutsche-rentenversicherung.de (www) berufliche-reha

Soft-Hyphens (U+00AD, auch als &shy;-Entity) werden vor dem Matching entfernt.
Exit 1 bei fehlender Assertion.
"""
import html as htmllib
import re
import sys

EV = '/Users/mac/agentic-business/barrierefrei-leads/research/evidence'


def load_text(fname, charset):
    raw = open(f'{EV}/{fname}', 'rb').read()
    txt = raw.decode(charset, errors='replace')
    txt = htmllib.unescape(txt)
    txt = re.sub(r'<script[^>]*>.*?</script>', ' ', txt, flags=re.S | re.I)
    txt = re.sub(r'<style[^>]*>.*?</style>', ' ', txt, flags=re.S | re.I)
    txt = re.sub(r'<[^>]+>', ' ', txt)
    txt = txt.replace('\xa0', ' ').replace('\u202f', ' ').replace('\u00ad', '')
    txt = re.sub(r'\s+', ' ', txt)
    return txt


def load_raw(fname):
    return open(f'{EV}/{fname}', 'rb').read().decode('utf-8', errors='replace')


FAIL = []
INFO = []


def assert_in(label, needle, text, ctx_before=90, ctx_after=90):
    pos = text.find(needle)
    if pos < 0:
        FAIL.append(label)
        print(f'FAIL  {label}: NOT FOUND: {needle!r}')
        return
    a = max(0, pos - ctx_before)
    print(f'PASS  {label}')
    print(f'      …{text[a:pos + len(needle) + ctx_after]}…')


# ---------- § 40 SGB XI (ISO-8859-1) ----------
s40 = load_text('foerder-281226-sgb11-40.html', 'iso-8859-1')
print('=' * 90)
print('§ 40 SGB XI — gesetze-im-internet (Abruf 28.12.2026)')
print('=' * 90)
assert_in('§40 Abs.2 42-Euro-Grenze', 'den Betrag von 42 Euro nicht übersteigen', s40)
assert_in('§40 Abs.2 Kostenerstattung', 'Kostenerstattung', s40)
assert_in('§40 Abs.3 zehn vom Hundert', 'zehn vom Hundert', s40)
assert_in('§40 Abs.3 25-Euro-Deckel', 'höchstens jedoch 25 Euro je Pflegehilfsmittel', s40)
assert_in('§40 Abs.4 subsidiär', 'subsidiär', s40)
assert_in('§40 Abs.4 Zweckformel', 'häusliche Pflege ermöglicht oder erheblich erleichtert', s40)
assert_in('§40 Abs.4 Selbständigkeit', 'selbständige Lebensführung des Pflegebedürftigen wiederhergestellt', s40)
assert_in('§40 Abs.4 4.180/Maßnahme', '4 180 Euro je Maßnahme', s40)
assert_in('§40 Abs.4 16.720 gesamt', '16 720 Euro', s40)
assert_in('§40 Abs.4 >4 anteilig', 'anteilig auf die Versicherungsträger', s40)
assert_in('§40 Abs.7 drei Wochen', 'drei Wochen', s40)
assert_in('§40 Abs.7 fünf Wochen', 'fünf Wochen', s40)
assert_in('§40 Abs.7 Genehmigungsfiktion', 'als genehmigt', s40)
assert_in('§40 Fußnote Betragsstand 1.1.2025', 'ab dem 1.1.2025', s40)
assert_in('§40 Abs.4 verbatim Ganzsatz (finanzierung/mieten [20]/[1])',
          'Die Zuschüsse dürfen einen Betrag in Höhe von 4 180 Euro je Maßnahme nicht übersteigen', s40)
n2027_40 = s40.count('2027')
print(f'info  §40-Seite „2027"-Treffer: {n2027_40} (Änderungsvorbehalt-Wache: erwartet 0)')

# ---------- KfW 455-B ----------
k455 = load_text('foerder-281226-kfw-455b.html', 'utf-8')
print('=' * 90)
print('KfW 455-B — kfw.de (Abruf 28.12.2026)')
print('=' * 90)
assert_in('455-B Antragstopp', 'können Sie nicht mehr beantragen', k455)
assert_in('455-B Money-Page-Verbatim „Diesen Zuschuss…', 'Diesen Zuschuss können Sie nicht mehr beantragen', k455)
assert_in('455-B Mittel ausgeschöpft', 'ausgeschöpft', k455)
assert_in('455-B laufende Anträge', 'Laufende Anträge nicht betroffen', k455)
assert_in('455-B Zusage reserviert', 'reserviert', k455)
assert_in('455-B 2027 Bundesmittel', '2027', k455)
assert_in('455-B nicht begonnen', 'noch nicht mit Ihrem Vorhaben begonnen', k455)
for m in re.finditer(r'2027', k455):
    a = max(0, m.start() - 140)
    INFO.append(f'455-B 2027-Kontext: …{k455[a:m.start() + 160]}…')
for m in re.finditer(r'Neustart|wieder möglich|erneut Bundesmittel|Bundeshaushalt 2027', k455, re.I):
    a = max(0, m.start() - 120)
    INFO.append(f'455-B Fall-a-Formulierung: …{k455[a:m.start() + 160]}…')
# Konditionen-Wache (25.12: keine Beträge auf der Seite):
for probe in ['4.000', '4 000', 'Bundeshaushalt 2027', 'Haushaltsmittel']:
    n = k455.count(probe)
    if n:
        p0 = k455.find(probe)
        INFO.append(f'455-B Konditionen-Needle {probe!r}: {n}×, erster Kontext: …{k455[max(0, p0 - 120):p0 + 180]}…')
    else:
        print(f'info  455-B Konditionen-Needle {probe!r}: 0× (kein 2027-Konditionstext)')
canon455 = re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', load_raw('foerder-281226-kfw-455b.html'))
print(f'info  455-B canonical: {canon455.group(1) if canon455 else "KEIN canonical gefunden"}')

# ---------- KfW 159 (zitierte Kanonikalform Umlaut+Slash) ----------
k159 = load_text('foerder-281226-kfw-159.html', 'utf-8')
print('=' * 90)
print('KfW 159 — kfw.de (Abruf 28.12.2026, kanonikal Umlaut+Slash)')
print('=' * 90)
assert_in('159 50.000/WE', '50.000 Euro', k159)
assert_in('159 Wohneinheit', 'Wohneinheit', k159)
assert_in('159 Haushaltsvorbehalt', 'Vorbehalt verfügbarer Haushaltsmittel', k159)
assert_in('159 kein Rechtsanspruch', 'Rechtsanspruch', k159)
assert_in('159 Fachunternehmen', 'Fachunternehmen', k159)
assert_in('159 vor Vertragsabschluss', 'vor dem Abschluss von Lieferungs- oder Leistungsverträgen', k159)
assert_in('159 Treppenlifte', 'Treppenlifte', k159)
assert_in('159 Kombination ausgeschlossen (FAQ-Verbatim)',
          'Kombination der Förderungen für die gleiche Maßnahme ist nicht möglich', k159)
assert_in('159 Kombination unterschiedlich (mietwohnung-Verbatim)',
          'Wird eine Maßnahme (z. B. Badumbau) mit dem Zuschuss der Pflegeversicherung gefördert, können andere Maßnahmen (z. B. Treppenlift) mit dem Kredit der KfW gefördert werden.', k159)
assert_in('159 Mieter ausdrücklich (mietwohnung [6])',
          'Privatpersonen (Eigentümer/innen und Mieter/innen, unabhängig vom Alter)', k159)
assert_in('159 Nachfinanzierung ausgeschlossen', 'Nachfinanzierung', k159)
print('info  159 statisch „ab -,-- %“ (Platzhalter):', 'ab -,-- %' in k159)
for probe in ['2,19', '2,35', '2,90', '2,92', '2,95', '3,00', '3,19', '3,25', '3,50']:
    zpos = k159.find(probe)
    if zpos >= 0:
        print(f'PASS-info 159 statischer Zins {probe}: …{k159[max(0, zpos - 160):zpos + 160]}…')
for m in re.finditer(r'Zinssatz', k159):
    a = max(0, m.start() - 60)
    INFO.append(f'159 Zinssatz-Kontext: …{k159[a:m.start() + 160]}…')
canon159 = re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', load_raw('foerder-281226-kfw-159.html'))
print(f'info  159 canonical: {canon159.group(1) if canon159 else "KEIN canonical gefunden"}')

# ---------- BMG Zuschüsse Wohnungsanpassung ----------
bmg = load_text('foerder-281226-bmg-wohnanp.html', 'utf-8')
print('=' * 90)
print('BMG Zuschüsse zur Wohnungsanpassung (Abruf 28.12.2026)')
print('=' * 90)
assert_in('BMG 4.180', '4.180 Euro', bmg)
assert_in('BMG 16.720', '16.720 Euro', bmg)
assert_in('BMG PG 1-5', 'Pflegegrade 1 bis 5', bmg)
assert_in('BMG Zweitzuschuss', 'zweites Mal', bmg)
print('info  BMG 2.090 Wohngemeinschaft:', '2.090' in bmg)
pos = bmg.find('2,19')
if pos >= 0:
    print(f'PASS-info BMG Zins-2,19-Kontext: …{bmg[max(0, pos - 220):pos + 220]}…')
else:
    print('FAIL-info  BMG Zins 2,19 NICHT mehr gefunden — Artikel hilfsmittel-dusch-wc zitiert die Passage!')
    FAIL.append('BMG Zins 2,19 (Artikel-Zitat ohne live Beleg)')

# ---------- NRW.BANK (Money-Page-Claim: zinsgünstige Darlehen bis 220.000 Euro) ----------
nrb = load_text('foerder-281226-nrwbank.html', 'utf-8')
print('=' * 90)
print('NRW.BANK Eigentumsförderung – Modernisierung (Abruf 28.12.2026)')
print('=' * 90)
assert_in('NRW.Bank 220.000', '220.000', nrb)
# Quelle schreibt die Zeile als Headline „Zinsgünstige Darlehen bis 220.000 €"
# (großes Z) — Needle bewusst als Substring 'insgünstige Darlehen' (30.11-Muster),
# um den beidseitigen Case-False-FAIL zu vermeiden; Money-Page-Claim ist kleingeschrieben.
assert_in('NRW.Bank zinsgünstige Darlehen (case-robust)', 'insgünstige Darlehen', nrb)
assert_in('NRW.Bank Darlehen-Kontext', 'Darlehen', nrb)

# ---------- StMB Bayern (Money-Page-Claim: leistungsfreies Baudarlehen bis 10.000 Euro) ----------
stmb = load_text('foerder-281226-stmb.html', 'utf-8')
print('=' * 90)
print('StMB Barrierefreies Wohnen (Abruf 28.12.2026)')
print('=' * 90)
assert_in('StMB 10.000', '10.000', stmb)
assert_in('StMB leistungsfrei', 'leistungsfrei', stmb)
assert_in('StMB Baudarlehen', 'Baudarlehen', stmb)

# ---------- § 35a EStG (badumbau-kosten: 20 % / 1.200 € / Arbeitskosten / Abs. 3 S. 2 verbatim) ----------
s35a = load_text('foerder-281226-estg-35a.html', 'iso-8859-1')
print('=' * 90)
print('§ 35a EStG — gesetze-im-internet (Abruf 28.12.2026)')
print('=' * 90)
assert_in('§35a Abs.3 20 Prozent', 'um 20 Prozent der Aufwendungen des Steuerpflichtigen', s35a)
assert_in('§35a Abs.3 1.200-Deckel', 'höchstens jedoch um 1 200 Euro', s35a)
assert_in('§35a Abs.3 S.2 verbatim (badumbau-kosten)',
          'Dies gilt nicht für öffentlich geförderte Maßnahmen, für die zinsverbilligte Darlehen oder steuerfreie Zuschüsse in Anspruch genommen werden', s35a)
assert_in('§35a Abs.5 nur Arbeitskosten', 'gilt nur für Arbeitskosten', s35a)
assert_in('§35a Abs.5 Rechnung+Konto', 'Rechnung erhalten hat und die Zahlung auf das Konto des Erbringers der Leistung erfolgt ist', s35a)

# ---------- DRV berufliche Reha (ohne-pflegegrad [20], www-Form) ----------
drv = load_text('foerder-281226-drv-berufliche-reha.html', 'utf-8')
print('=' * 90)
print('DRV Berufliche Rehabilitation (Abruf 28.12.2026, www-Form)')
print('=' * 90)
assert_in('DRV Wohnbereich-Verbatim', 'Um- und Ausbau Ihres Wohnbereichs', drv)
assert_in('DRV Arbeitsplatz-Verbatim', 'Ihren Arbeitsplatz möglichst barrierefrei und selbständig zu erreichen', drv)
assert_in('DRV Lebensqualität-Verbatim', 'nicht in erster Linie einer besseren Lebensqualität dienen', drv)
assert_in('DRV Wohnungstür-Verbatim', 'vor der Haus- bzw. vor der Wohnungstür', drv)

print('=' * 90)
for line in INFO:
    print('INFO ', line)
print('=' * 90)
if FAIL:
    print(f'ERGEBNIS: {len(FAIL)} Assertion(s) FEHLGESCHLAGEN: {FAIL}')
    sys.exit(1)
print('ERGEBNIS: alle Assertionen PASS — Live-Content-Zahlen stimmen zum Quellenstand 28.12.2026.')
