# Region-Screen Thüringen + Sachsen-Anhalt (Stand: 03.12.2026) — Belege Wohnraumanpassungs-/Barrierereduzierungs-Förderung

Belege-ONLY-Lauf (kein Content-JSON, keine Renderer-Änderungen, keine Commits) für eine mögliche achte
Region-Seite (Wohnraumanpassung für selbstgenutztes Wohneigentum, Treppenlift-Kontext). Alle Zitate
verbatim von offiziellen Primärquellen, live abgerufen am 03.12.2026. Rohtexte/Extrakte:
`research/evidence/region-screen-031226/{thueringen,sachsen-anhalt}/` (je Quelle Abruf + Extrakt-TXT;
für 4 mehrspaltige/einspaltige PDFs zusätzlich `.layout.txt`, für die ThüBaFF-RL zusätzlich `.raw.txt`).
Ledger (BW/NDS-Format): `research/region-screen-031226-thueringen-ledger.json` +
`research/region-screen-031226-sachsen-anhalt-ledger.json`. Maschineller Verbatim-Check:
`python3 research/check_quotes_region_screen_031226_th_sa.py` →
**TH: 9 Quellen | 73 Zitate | PASS: 73 | FAIL: 0 (+9 Needle-Checks PASS) — SA: 18 Quellen | 110 Zitate |
PASS: 110 | FAIL: 0 (+19 Needle-Checks PASS) — gesamt 183 PASS / 0 FAIL, Exit 0.**
Normalisierung: U+00AD strippen, NBSP/U+202F → Leerzeichen, De-Hyphenation am Zeilenumbruch
(Großbuchstaben-Heuristik), Whitespace-Collapse inkl. Formfeed an PDF-Seitenumbrüchen;
gesetze-im-internet cp1252-Dekodierung vor Extraktion.
Achtung Parallel-Lauf im selben Repo: Schleswig-Holstein/Hamburg (Agent 2) schreibt nach
`research/evidence/region-screen-031226/{schleswig-holstein,hamburg}/` mit eigenen Ledgers und
`research/check_quotes_region_screen_031226.py` — dieser Lauf hat eigene Präfixe (`thueringen`,
`sachsen-anhalt`, `..._th_sa.py`) und die fremden Ordner/Dateien nicht berührt.

## VERDICT

**TH: Belegbar — aber nur mit geschlossen-Programm-Flag und schwächster Treppenlift-Position des
bisherigen Screens.** Das einzige einschlägige Landesprogramm ist das Thüringer
Barrierefreiheitsförderprogramm (ThüBaFF, Thüringer Aufbaubank), RL vom 17.03.2026 für die
Programmjahre 2026–2030 (Geltung bis 31.12.2030) — **die Antragstellung ist amtlich geschlossen**:
„Die Antragstellung ist aktuell nicht mehr möglich. Auf Grund der begrenzt zur Verfügung stehenden
Haushaltsmittel musste das Programm geschlossen werden." (Programmseite, „zuletzt aktualisiert am
27.07.2026"). Treppenlift steht zwar **namentlich in RL UND Programm-FAQ** (9 Treffer in der RL über
3 Extrakt-Modi, 6× auf der Programmseite), aber nur als „nur in begründeten Einzelfällen und nur zur
Erschließung eines Treppenhauses je Gebäude förderfähig" (RL Ziff. 2 a), je Lift max. 10.000 €
anrechenbar (Ziff. 5) — und das Programm zielt auf Infrastruktur-Barrierefreiheit nach UN-BRK
(Maßnahme III.2 des Thüringer Maßnahmenplans 2.0: Gebäude-Zugänge, Straßen/Wege/Plätze, Fahrzeuge,
IKT), nicht auf Wohnraumanpassung im Selbstnutzer-Fokus. Harte Randbedingungen: 7.500-€-
Mindestausgaben, 50 % Fördersatz/max. 11.000 € für natürliche Personen, Stellungnahme des
kommunalen Behindertenbeauftragten nötig, Beginn erst nach Bescheid, „Kombinationen mit anderen
Landesprogrammen sind ausgeschlossen". Darlehensroute EigenheimPlus (bis 250.000 €, offen laut Seite
06.10.2026) nennt Barrierereduzierung **nicht** (0× im Programmkontext). PSP nur 7 landesweit
(keine Flächendeckung; ergänzend Kommunen-Beratungsangebote). Für die Region-Seite: nur mit
explizitem „Antragstellung derzeit nicht möglich (Stand 27.07.2026)"-Banner + Treppenlift-Einzelfall-
Kennzeichnung denkbar.

**SA: Belegbar — mit engerer Kennzeichnung als Darlehen-Route mit Antragsstopp.** Sachsen-Anhalt
MODERN (Investitionsbank Sachsen-Anhalt, „Fonds Wohnraumförderung Sachsen-Anhalt") ist das
schlagendste Landesargument: das Merkblatt „Altengerecht Umbauen" (Stand 09.09.2025) definiert
„barrierereduzierende Maßnahmen in bestehenden Wohngebäuden" über 7 Förderbereiche und nennt im
Förderbereich 3 „Vertikale Erschließung/Überwindung von Niveauunterschieden" **„Treppenlifte oder
andere ergänzende mechanische Fördersysteme" namentlich**, mit DIN-18040-2-Pflicht bei Herstellung
von Barrierefreiheit und Anlehnung an KfW-Merkblatt 159. ABER: (1) Es ist ein **zinsgünstiges
Darlehen, kein Zuschuss** (2,00 % nominal/2,02 % effektiv, Laufzeiten 10/20/30 Jahre, „Gültig ab:
21. Juli 2025"); (2) **Antragsstopp seit 01.10.2026**: „Aufgrund der aktuell sehr hohen Nachfrage
können in den Förderprogrammen Sachsen-Anhalt MODERN und IB-Förderdarlehen Wohneigentum ab dem
1. Oktober 2026 bis auf Weiteres keine neuen Förderanträge angenommen werden." + „Eine Bereitstellung
zusätzlicher Mittel wird derzeit geprüft." (3) Die Vergabegrundsätze rahmen es als Lücken-Finanzierer
(„Schließung von Finanzierungslücken für die Investoren, denen die Hausbank die Vergabe von Darlehen
… verwehrt"). Alle übrigen IB-Zuschussprogramme sind für die Zielgruppe gesperrt oder falsch:
„WOHNRAUM HERRICHTEN" (50 %/max. 10.000 € je WE) nur für Wohngebäude „mit mindestens drei
Mietwohnungen" + Programm-Ende; „Aufzugsprogramm 2024" nur „private und gewerbliche Vermieter" +
geschlossen; die MID-Aufzugsförderung (3 Mio. €, PM 61/2026) nur kommunale Wohnungsgesellschaften —
dort heißt es zu Treppenliften ausdrücklich „nicht Gegenstand der Förderung". PSP-Begriff existiert
in SA nicht (0× auf der offiziellen Beratungsseite); Landesmodell ist die „Vernetzte Pflegeberatung"
(seit 2010, MSAGS + Spitzenverbände + Kassen, „141 Beratungsstellen" in allen 11 Landkreisen und
3 kreisfreien Städten). EGH über örtliche Sozialämter (LAS: „Dafür arbeiten wir zusammen mit den
Sozialämtern der Landkreise und kreisfreien Städte"), überörtlich Sozialagentur; Gesamtplansystem
heißt „ELSA". Für die Region-Seite: MODERN-Konditionen nie als „Zuschuss" formulieren, Antragsstopp
strikt mit „Stand 01.10.2026" datieren + IB-Hotline als Prüfhinweis, Treppenlift-Zitat aus dem
Merkblatt (nicht von der Programmpage) führen.

Beiden Ländern gemeinsam: Weg 1 (Pflegekasse § 40 Abs. 4 SGB XI, 4.180 €/16.720 €, 3-/5-Wochen-
Fristen mit Genehmigungsfiktion) und Weg 3 (§ 113/77 SGB IX) sind frisch belegt; Mieter-Route läuft
in TH und SA rein über § 554 BGB + Pflegekasse (kein Landesprogramm nimmt Mieter ausdrücklich auf).

## 1. TH — Weg 2: ThüBaFF (geschlossen) + EigenheimPlus

- **Name/Rechtsgrundlage:** „Richtlinie zur Förderung der Barrierefreiheit (Thüringer
  Barrierefreiheitsförderprogramm – ThüBaFF) – Programmjahre 2026 - 2030", Erfurt, den 17.03.2026
  (gezeichnet vom Thüringer Landesbeauftragten für Menschen mit Behinderung en, i. V. Markus Lorenz);
  „Diese Richtlinie tritt am Tag nach der Veröffentlichung im Internet in Kraft und mit Ablauf des
  31. Dezember 2030 außer Kraft." Vorgänger-RL (2024–2025) „zum 31.12.2025 außer Kraft getreten".
- **Träger/Bewilligung:** „Über die Gewährung der Zuwendung entscheidet die Thüringer Aufbaubank als
  Bewilligungsbehörde namens und im Auftrag des Freistaates Thüringen per schriftlichem oder
  elektronischem Bescheid." Antrag über das Antragsportal/Thüringer Förderportal.
- **Status (datiert):** Programmseite „zuletzt aktualisiert am 27.07.2026": „Die Antragstellung ist
  aktuell nicht mehr möglich. Auf Grund der begrenzt zur Verfügung stehenden Haushaltsmittel musste
  das Programm geschlossen werden." Kein Wiederöffnungsdatum amtlich publiziert.
- **Konditionen (RL Ziff. 5, verbatim):** Zuschuss „in Form einer Anteilsfinanzierung in Höhe von
  50 Prozent, im Falle von Gebietskörperschaften in Höhe von 60 Prozent"; „Ist das Vorhaben
  Bestandteil eines kommunalen Maßnahmenplans gemäß § 6 Absatz 2 ThürGIG, so beträgt der Fördersatz
  80 Prozent"; Deckel „110 000 €", für natürliche Personen „11 000 €"; Mindestausgaben „7 500 Euro im
  Ganzen übersteigen"; Treppenlift-Deckel „je Treppenlift höchstens 10 000 € berücksichtigungsfähig".
- **Beginn/Nachrang:** Beginn erst nach Zuwendungsbescheid (formloser Vorzeitigen-Beginn möglich);
  „Die Zuwendungen nach dieser Richtlinie sind zusätzliche Hilfen, welche nachrangig gewährt
  werden."; kein Rechtsanspruch; „Kombinationen mit anderen Landesprogrammen sind ausgeschlossen"
  (FAQ).
- **Pflicht-Appendix:** Stellungnahme des zuständigen kommunalen Behindertenbeauftragten bei Antrag
  UND Verwendungsnachweis (FAQ + RL Ziff. 7.2/7.5); Mehrfachanträge: „Fördergegenstände, die
  unterschiedliche Obergrenzen haben ( z.B. Treppenlift, Fahrzeug), einzeln beantragt werden."
- **EigenheimPlus (TAB, Seite 06.10.2026, offen):** zinsgünstiger Kredit „Erwerb und/oder
  Modernisierung von überwiegend selbst genutztem Wohneigentums [sic] in Thüringen", 5.000–250.000 €,
  bis 100 % Finanzierungsanteil, Laufzeiten 5/10/20/30 Jahre, „Kombinierbarkeit mit anderen
  Förderprogrammen: ja", Antrag vor Vertrag über die Hausbank; kein Barrierereduzierungs-Fokus im
  Programmkontext („Treppenlift" 0×, „barrierefrei" nur als PDF-A11y-Dateikürzel „barrierearm_KI").

### Treppenlift-Nennung in TH (Count je Dokument, maschinell geprüft)

| Dokument | Treppenlift |
|---|---|
| RL ThüBaFF 2026–2030 (Join aus .txt/.layout/.raw, je 3 Fundstellen) | **9× = 3 Fundstellen** (Ziff. 2 a „nur in begründeten Einzelfällen … Erschließung eines Treppenhauses je Gebäude"; Ziff. 5 „Einbau von Treppenliften … je Treppenlift höchstens 10 000 €") |
| ThüBaFF-Programmseite 2026–2030 | **6×** (Konditionstabelle „8.000EUR für Fahrzeug/Treppenlift" [sic], „Per ein Treppenlift max. 10.000 EUR" [sic], FAQ „Sind Treppenlifte/Aufzüge förderfähig?" mit Wohnen-Bezug + ThürVVTB/DIN-18065-Rettungsweg-Nachweis) |
| ThüBaFF-Seite 2024–2025 (ausgelaufen) | 0× |
| TAB EigenheimPlus | 0× |
| TMASGFF EGH-/PSP-Seiten | 0× |
| Bundesrecht (§ 40 SGB XI, § 113/77 SGB IX, § 554 BGB) | 0× (bundesweit ohne Gerätelisten) |

## 2. TH — Weg 3/4: EGH + Mieter + Pflegekasse + PSP

- **Rechtsroute:** § 113 SGB IX („Leistungen zur Sozialen Teilhabe sind insbesondere 1. Leistungen
  für Wohnraum,") + § 77 SGB IX — fresh 03.12.2026 (URL-Pfad sgb_9_2018).
- **EGH-Träger:** TMASGFF-Seite (soziales.thueringen.de): Landesrahmenvertrag nach § 131 Abs. 1
  SGB IX; Teilhabekommission „setzt sich aus Vertreterinnen und Vertretern des Landes (überörtlicher
  Träger der Eingliederungshilfe), der Landkreise und kreisfreien Städte (örtliche Träger der
  Eingliederungshilfe), …" — TH hat 17 Landkreise + 6 kreisfreie Städte als örtliche Träger.
  **Keine amtliche EGH-Leistungsseite mit Formlosigkeit/Fristen in diesem Lauf** (Formular
  SGB-086-DE-FL „Antrag auf Gewährung von Leistungen der Eingliederungshilfe nach Teil 2 SGB IX",
  Stand 07-2026, im Zentralen Thüringer Formularpool inkl. Rubrik „Leistungen für Wohnraum" gefunden,
  aber nicht als Ledger-Quelle gesichert) — Formulierung ohne TH-spezifische Fristen halten.
- **Mieter:** kein Landesprogramm-Ansatz; § 554 BGB (fresh, Titelfassung „Barrierereduzierung,
  E-Mobilität, Einbruchsschutz und Steckersolargeräte") + Pflegekasse.
- **Pflegekasse:** § 40 SGB XI fresh („4 180"/„16 720" mit Amts-Leerzeichen, 3-/5-Wochen-Fristen,
  Genehmigungsfiktion) — bundesweit, nur Verweis.
- **PSP:** TMASGFF „Kontakt- und Beratungsstellen": genau **7 Pflegestützpunkte** (Jena, Kyffhäuserkreis,
  Landkreis Nordhausen, Saale-Holzland-Kreis, Landkreis Schmalkalden-Meiningen, Suhl, Weimar);
  „Weiterhin haben einige Kommunen, in denen kein Pflegestützpunkt existiert, eigene
  Beratungsangebote für den Fall der Pflegebedürftigkeit." — **keine Flächendeckung**; PSP-Nummer nie
  als „in jedem Kreis" formulieren.

## 3. SA — Weg 2: IB MODERN (Antragsstopp) + gesperrte/ Fremd-Zielgruppen-Programme

- **Name/Träger:** „Sachsen-Anhalt MODERN" — „Das IB-Darlehen zur energieeffizienten und
  altersgerechten Wohnraummodernisierung", Investitionsbank Sachsen-Anhalt, aus „Fonds
  Wohnraumförderung Sachsen-Anhalt". Vergabegrundsätze (Stand: 15.10.2025): Darlehen „zur
  langfristigen Finanzierung von Maßnahmen an selbstgenutzten oder vermieteten Wohngebäuden";
  Adressat: „Privatpersonen und private Vermieter" + gewerbliche Vermieter/Wohnungsunternehmen.
- **Status (datiert):** „…können in den Förderprogrammen Sachsen-Anhalt MODERN und IB-Förderdarlehen
  Wohneigentum ab dem 1. Oktober 2026 bis auf Weiteres keine neuen Förderanträge angenommen werden."
  + „Eine Bereitstellung zusätzlicher Mittel wird derzeit geprüft. Wir bitten um Ihr Verständnis."
  (beide Programmseiten, live 03.12.2026). Zins-Tabelle „Gültig ab: 21. Juli 2025".
- **Konditionen (Altersgerechtes Umbauen, Programmseite-Tabelle):** nominal 2,00 %/effektiv 2,02 %
  p. a., Laufzeiten „10/ 20/ 30 Jahre", Zinsbindung „jeweils 10 Jahre", tilgungsfrei „jeweils
  1 Jahr"; Merkblatt: „Darlehen bis zur vollen Höhe des Finanzierungsbedarfs (min. 10.000 Euro)".
- **Barrierereduzierung/Treppenlift (Merkblatt „Altengerecht Umbauen", Stand 09.09.2025):**
  „Gefördert werden barrierereduzierende Maßnahmen in bestehenden Wohngebäuden, die als Maßnahmen in
  den Förderbereichen 1 bis 7 untenstehend beschrieben sind oder die zur Herstellung von
  Barrierefreiheit gemäß DIN 18040-2 erforderlich sind"; Förderbereich 3 „Vertikale
  Erschließung/Überwindung von Niveauunterschieden": „Treppenlifte oder andere ergänzende
  mechanische Fördersysteme" + „Barriere reduzierende Umgestaltung von Treppenanlagen"; „Alle
  Maßnahmen sind durch Fachunternehmen des Bauhandwerks auszuführen. Bei Herstellung von
  Barrierefreiheit ist die DIN 18040-2 einzuhalten."; Anlage definiert „Technische
  Mindestanforderungen … zum barrierereduzierenden Umbau bestehender Wohngebäude" (Treppenlift 0× in
  der Anlage). Fußnote: „Die inhaltlichen Angaben entsprechen im Wesentlichen dem KfW-Programm-
  Merkblatt Nr. 159."
- **Nachrang/Lücken-Charakter (Vergabegrundsätze):** „Das Förderprogramm dient der Schließung von
  Finanzierungslücken für die Investoren, denen die Hausbank die Vergabe von Darlehen zur Umsetzung
  vorgenannter Maßnahmen außerhalb von Bonitätsgründen verwehrt." + „Ein Rechtsanspruch auf die
  Gewährung der Darlehen besteht nicht."
- **Gesperrte/Fremd-Zielgruppen-Programme (alle mit Primärbeleg):** „WOHNRAUM HERRICHTEN"
  (Zuschuss 50 %/max. 10.000 € je WE, aber „Wohngebäuden mit mindestens drei Mietwohnungen" +
  10-jährige WBS-/6-€-m²-Mietbindung + „Eine Antragsstellung in diesem Programm ist nicht mehr
  möglich."); „Aufzugsprogramm 2024" (nur „private und gewerbliche Vermieter", „Eine Antragstellung
  in diesem Förderprogramm ist nicht mehr möglich."); MID-Aufzugsförderung (PM 61/2026 v. 02.05.2026,
  3 Mio. € Sondervermögen „Infrastruktur", 50 %/max. 10.000 € je Wohnung/max. 120.000 € je Anlage,
  aber „kommunaler Wohnungsgesellschaften"; Fördergrundsätze: Treppenlifte nur als Begleitmaßnahme,
  „Die unter Buchstabe a aufgeführten erforderlichen barrierereduzierenden Maßnahmen sind nicht
  Gegenstand der Förderung."); IB-Förderdarlehen Wohneigentum (gleicher Antragsstopp);
  IB-Wohneigentumsprogramm (offen, aber Erwerb/Neuschaffung „zur Selbstnutzung" — kein
  Bestands-Umbau-Programm).
- **Kommunale Darstellung (nichtamtlich):** Stadt Halle Serviceportal beschreibt „Aufzugsprogramm"
  mit „Einbau von Treppenliften" unter „50 % … maximal jedoch 10.000 EUR pro Wohneinheit" — undatiert
  und nicht dem aktiven IB-Programmkatalog zuordenbar; nur als kommunales Serviceportal-Kontext
  führen, nie als Konditionsquelle.

### Treppenlift-Nennung in SA (Count je Dokument, maschinell geprüft)

| Dokument | Treppenlift |
|---|---|
| MODERN Merkblatt „Altengerecht Umbauen" (Join .txt + .layout, je 1) | **2× = 1 Fundstelle namentlich** (Förderbereich 3: „Treppenlifte oder andere ergänzende mechanische Fördersysteme") |
| MID Fördergrundsätze „Aufzugsförderung" (Join .txt + .layout, je 1) | **2× = 1 Fundstelle** — aber ausdrücklich „nicht Gegenstand der Förderung" (nur Begleitmaßnahme bei kommunalen WGs) |
| Stadt Halle Serviceportal (nichtamtlich) | 1× („Einbau von Treppenliften") |
| MODERN Programmpage / Anlage / Vergabegrundsätze | 0× |
| IB-Förderdarlehen Wohneigentum / IB-Wohneigentumsprogramm | 0× |
| WOHNRAUM HERRICHTEN / Aufzugsprogramm 2024 / MID PM 61/2026 | 0× |
| LAS-/Sozialagentur-EGH-Seiten / Vernetzte Pflegeberatung / Bundesrecht | 0× |

## 4. SA — Weg 3/4: EGH + Mieter + Pflegekasse + Beratung

- **Rechtsroute:** § 113/77 SGB IX (fresh, wie TH) — identikop Belege.
- **EGH-Träger:** LAS (las.sachsen-anhalt.de): Leistungen „werden auf Antrag gewährt"; „Dafür
  arbeiten wir zusammen mit den Sozialämtern der Landkreise und kreisfreien Städte"; Gesamtplansystem:
  „Das Instrument zur Ermittlung des Hilfebedarfes ist der Gesamtplan. Im Land Sachsen-Anhalt heißt
  das Instrument ELSA." (Link-Grenzen erzeugen Leerzeichen vor Satzzeichen — Zitate entsprechend
  geführt). Überörtlich: „Die Sozialagentur Sachsen-Anhalt nimmt die Aufgabe des Landes
  Sachsen-Anhalt als Träger der Eingliederungshilfe bzw. als überörtlicher Sozialhilfeträger zur
  Durchführung von Klageverfahren grundsätzlich selbst wahr." (mlu.sachsen-anhalt.de). SA hat
  11 Landkreise + 3 kreisfreie Städte (Magdeburg, Halle (Saale), Dessau-Roßlau).
  **Keine Formlosigkeits-/Fristen-Aussage amtlich gerendert** (Bürgerservice-Detail = SPA-Shell,
  3,9 KB ohne Content) — Formulierung analog NDS nur mit Antrags-Grundsatz führen.
- **Wohnen-Leistungen (Sozialagentur-Seite):** „Die Teilhabeleistungen werden unabhängig vom Ort und
  der Art des Wohnens gewährt" — Wohnformen-Aufzählung, keine Baumaßnahmen-Liste (Treppenlift 0×).
- **Mieter:** § 554 BGB (fresh) + Pflegekasse — kein Landesprogramm-Ansatz.
- **Pflegekasse:** § 40 SGB XI fresh (identikop TH).
- **Beratung (PSP-Äquivalent):** „Vernetzte Pflegeberatung Sachsen-Anhalt" (pflegeberatung-
  sachsen-anhalt.de): seit 2010 „in Kooperation des Ministeriums für Arbeit, Soziales, Gesundheit
  und Gleichstellung …, den kommunalen Spitzenverbänden und den gesetzlichen Kranken- und
  Pflegekassen in den 11 Landkreisen und 3 kreisfreien Städten aufgebaut"; Ziel „flächendeckende …
  Beratung … in den 141 Beratungsstellen der Kassen und Kommunen"; individuelle Pflegeberatung nach
  § 7a SGB XI. **„Pflegestützpunkt" 0× auf der Seite** — PSP-Terminologie für SA nicht übernehmen.

## 5. VERWORFENE Kandidaten (mit Begründung)

| Kandidat | Grund (mit Beleg) |
|---|---|
| IB „WOHNRAUM HERRICHTEN" | Zuschuss 50 %/max. 10.000 € je WE klingt passend, aber nur „Wohngebäuden mit mindestens drei Mietwohnungen" + WBS-/Mietpreis-Bindung 10 Jahre/6 €/m² UND „Eine Antragsstellung in diesem Programm ist nicht mehr möglich." — Selbstnutzer doppelt ausgeschlossen. |
| IB „Aufzugsprogramm 2024" | Zielgruppe „Private und gewerbliche Vermieter" (Selbstnutzer nein), Programm „nicht mehr möglich", Aufzug-Fokus (Treppenlift 0×). |
| MID-Aufzugsförderung 2026 (PM 61/2026 + Fördergrundsätze) | „kommunale Wohnungsgesellschaften" als Zuwendungsempfänger; Treppenlift-Erwähnung nur für barrierereduzierende Begleitmaßnahmen, „nicht Gegenstand der Förderung"; Mindestinvestition 50.000 €. |
| IB-Wohneigentumsprogramm (offen) | Erwerbs-/Neubauprogramm („Neuschaffung und Ersterwerb … zur Selbstnutzung"); Modernisierung nur „ggf. einschließlich nachfolgender" beim Erwerb — kein Bestands-Umbau. |
| IB-Förderdarlehen Wohneigentum | Gleicher Antragsstopp 01.10.2026; Erwerbs-Fokus („Bau, Erwerb, Modernisierung und Erweiterung einer selbstgenutzten Immobilie") ohne Barrierereduzierungs-Programmlogik. |
| TAB EigenheimPlus als „Barrierereduzierungs-Förderung" | Nur als generische Kreditroute führen — „Treppenlift" 0×, Barrierereduzierung im Programmkontext nicht benannt („barrierefrei"-Treffer sind PDF-A11y-Furniture „barrierearm_KI"). |
| ThüBaFF 2024–2025 (alte RL) | Zum 31.12.2025 außer Kraft; Seite nur noch für Abruf/VWN bestehender Bescheide. |
| KfW 455-B/159 | Kein frischer Pull in diesem Lauf (Budget) — Stand aus BW/NDS-Läufen 25./26.11.2026 übernehmen (455-B gestoppt, 159 aktiv), vor Build live gegenprüfen. |
| Sekundärportale (heimsicher.de, liftrechner.de, 60plusminus, regional-treppenlift, ee-experten, ts-treppenlifte-Mappe) | Treppenlift-Verkaufs-/Content-Interesse; konsistent zu den Primärbelegen (TH: ThüBaFF geschlossen/Treppenlift Einzelfall; SA: MODERN-Stopp 01.10.2026), aber keine Übernahme von Zahlen — nicht ins Ledger. |
| Weg 1 Pflegekasse als eigenes Kapitel | Bundesweit ohne Beträge aufs Region-Layout (Schema); § 40-Belege als Verweis-Grundlage im Ledger geführt. |

## 6. Offene Fragen / Für den Parent

1. **TH-Wiederöffnung ThüBaFF:** Kein datierter Wiederöffnungs-Hinweis auf der TAB-Seite (nur
   „aktuell nicht mehr möglich", Stand 27.07.2026). Falls die Region-Seite gebaut wird: Status-Satz
   strikt „Stand: 27.07.2026" + TAB-Servicecenter (0800 5565156) als Prüfhinweis; vor Build
   live-readback der Programmseite.
2. **TH-EGH-Leistungsseite mit Formlosigkeit/Fristen:** soziales.thueringen.de behandelt nur
   Weiterentwicklung/LRV; das zentrale Antragsformular SGB-086-DE-FL (07-2026, mit Rubrik
   „Leistungen für Wohnraum") ist im Zentralen Thüringer Formularpool (thformular.thueringen.de)
   gefunden, aber nicht als Ledger-Quelle gesichert — vor Content-Bau nachholen.
3. **TAB-Wohnungsbauförderung/Mietwohnungsbau:** Programmseite nicht gezogen (vermutete URL 404;
   Zielgruppen-Klärung „nur Mietwohnungsbau/kommunale Träger?" bleibt unbelegt) — für den Parent nur
   als Prüfpunkt über den TAB-Förderfinder.
4. **SA-MODERN-Wiederaufnahme:** IB sagt „Eine Bereitstellung zusätzlicher Mittel wird derzeit
   geprüft." ohne Datum — Entscheidung über die Region-Seite hängt daran; live-readback vor Build
   (Programmseiten MODERN + IB-Förderdarlehen Wohneigentum).
5. **SA-EGH-Formlosigkeit/Fristen:** Bürgerservice-Detail (buerger.sachsen-anhalt.de, pstId=376178648)
   ist SPA-Shell ohne serverseitigen Content (3,9 KB) — Formlosigkeit/Antragsmonat analog NDS nur
   als vorsichtige Formulierung oder via Browser-Render nachholen.
6. **Halle-Serviceportal-Datierung:** Treppenlift-Block („Aufzugsprogramm") ist undatiert und passt
   nicht zum aktiven IB-Katalog — vor Zitierung klären, ob eine neue Landesseite existiert.
7. **KfW-Weg 4:** kein frischer Pull — Stand 25./26.11.2026 (455-B gestoppt, 159 aktiv) aus den
   Vortages-Evidenzen übernehmen, vor Build live gegenprüfen.
8. **SA-„Pflegebegleitanlage"/weiteres PSP-Äquivalent:** über die 141 Beratungsstellen hinaus keine
   kommunale PSP-Liste amtlich gefunden — wenn die Region-Seite eine Beratungslandkarte braucht,
   Beratungsstellen-Verzeichnis der pflegeberatung-sachsen-anhalt.de-Seite einzeln sichern.

## 7. Fallen/Technik (für die nächsten Region-Läufe)

- **mid.sachsen-anhalt.de:** alte dateiadmin-/Pfad-URLs liefern 404-Shell; PDFs nur über den
  `/api/media/<URL-kodierter Name>?collection=document`-Endpunkt (Umlaute/En-Dash kodieren).
- **gesetze-im-internet:** `sgb_9/__113.html` ist 404 — aktiver Pfad `sgb_9_2018/__113.html`
  (ebenso § 77); cp1252-Dekodierung im Extraktor beibehalten; Tausendertrenner „4 180"/„16 720"
  via NBSP-Normalisierung neutral.
- **Soft-Hyphen-Sics:** MODERN-Vergabegrundsätze produzieren „SachsenAnhalt" (Extraktor schluckt
  Soft-Hyphen mid-line) — Zitat wörtlich geführt; MODERN-Merkblatt: De-Hyphenation schluckt den
  Bindestrich der Domain („www.ibsachsen-anhalt.de" [sic]) — URLs nie aus PDF-Extrakten zitieren.
- **IB-Seiten (ib-sachsen-anhalt.de):** Content steht bei allen Programmseiten im unteren Bereich
  des Extrakts (~Zeile 1350+); Navigation oben ignorieren; Konditions-Tabellen nur als kurze
  Einzelfragmente zitieren („Gültig ab: 21. Juli 2025").
- **aufbaubank.de/thueringen.de liefern vollen Content via curl** (anders lfi-mv.de im MV-Lauf) —
  kein Wayback nötig; „zuletzt aktualisiert am …" je Seite als Status-Datierung übernehmen.
- **Link-Grenzen in Landeseiten (LAS/mk-EGH):** Leerzeichen vor Satzzeichen („Eingliederungshilfe .")
  — Zitate ohne solche Stellen wählen oder an den Grenzen splitten.
- **TAB-Tabelle ThüBaFF:** Konditionstabelle zerfällt im Extrakt in Einzelzeilen — Zeilenfragmente
  („Per ein Treppenlift max. 10.000 EUR Ausgaben förderfähig") statt Verbundzitate.
- **Needle-Semantik:** Treppenlift-Expected über den Join ALLER je Quelle gelisteten Evidence-Dateien
  (RL TH: 3 Modi × 3 Fundstellen = 9; Merkblatt/MID-Grundsätze SA: 2 Modi × 1 = 2) — wie im
  271126-Lauf.
- **Parallel-Lauf im gleichen Repo:** Ein zweiter Agent schreibt gleichzeitig nach
  `research/evidence/region-screen-031226/{schleswig-holstein,hamburg}/` — eigene Dateinamen-Prefixe
  nutzen, fremde Ordner nicht anfassen (hier eingehalten: `thueringen`/`sachsen-anhalt`/
  `check_quotes_region_screen_031226_th_sa.py`/`region-screen-031226-th-sa.md`).
