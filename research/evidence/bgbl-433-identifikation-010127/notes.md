# BGBl. 2026 I Nr. 433 (BMEL-Bürokratierückbau) — Identifikation + SGB-XI-Screening — 01.01.2027

**Ergebnis in einem Satz:** BGBl. I Nr. 433 ist das BMEL-Gesetz „für Bürokratierückbau im Bereich des Bundesministeriums für Landwirtschaft, Ernährung und Heimat sowie in weiteren Bereichen" (G v. 21.12.2026, verkündet 29.12.2026); seine SGB-XI-Änderung (final **Artikel 8**) ist eine **reine Verweis-Bereinigung** in § 66 SGB XI (Ausgleichsfonds) — „die §§ 84 und 86" → „sowie § 86" — ohne Beträge, Leistungsregeln oder Verfahren; **Korpus-Screening: 0 betroffene Claims → keine Content-Aktion**. Der NEU-Trigger aus PNOG-Readback #10 ist damit erfüllt und abgehakt.

## 1. Identifikationskette

- **Titel/Verkündung:** recht.bund.de BGBl-1-Verzeichnis (Suchindex-Abzug): „BGBl. 2026 I Nr. 433 vom 29.12.2026", Ausfertigungsdatum 21.12.2026, Federführung BMEL, FNA 7823-7 / 2125-44, Sachgebiet u. a. Sozialgesetzbuch.[1] Direkter Abruf (regelungstext.pdf v1/v2, ELI) = **403-WAF** für curl-Egress (548-B-Fehlerseite, md5 `4b074b0b59693fa9f94fb71b175fb187` — als Fehlerseite verworfen, nicht als Evidenz); einzelne Artikelworte sind via Firecrawl-Snippet des Regelungstexts sichtbar (u. a. „Artikel 13 Inkrafttreten: Dieses Gesetz tritt am Tag nach der Verkündung in Kraft").[1]
- **Zustimmungskette:** BT-Beschluss am 10.12.2026 (115. Sitzung) auf der Ausschussfassung 21/9676 (Entwurf 21/8408; 1. Lesung 15.10.2026).[2][5] Bundesrat-Zustimmung mit Maßgaben am 18.12.2026 (BMEL-PM).[7]
- **Artikel-Umnummerierung (BR-Maßgabe 725/26, verbatim):** „3. Die Artikel 7 bis 9 werden zu den Artikeln 6 bis 8." → **finale Artikel 8 = BT-Artikel 9** = „Änderung des Elften Buches Sozialgesetzbuch". Ferner Maßgabe-Verbatim: „Artikel 13 Inkrafttreten — Dieses Gesetz tritt am Tag nach der Verkündung in Kraft." (= 30.12.2026).[2]
- **Inkrafttreten korroboriert:** Sekundärquelle Dr.Web (30.12.2026): „am 29. Dezember im Bundesgesetzblatt erschienen und am Tag darauf in Kraft tritt".[6]

## 2. Art. 8 (SGB XI) — Inhalt + gii-Readback (01.01.2027 live)

- **Änderungsumfang laut BT-Fassung (staatsblick-Abzug):** „Artikel 9: Änderung des Elften Buches Sozialgesetzbuch (1) … Wörter ersetzt: bisher „; die §§ 84 und 86“ künftig „sowie § 86“" — **eine einzige Wortersatz-Änderung**; die Verweisstreichung folgt demselben Gesetz Artikel 7 (final Art. 6), das **§ 84 des Vierten Buches aufhebt** („§ 84 (weggefallen)").[3]
- **gii-Textzustand bestätigt die Umsetzung:** Stand-Header der Gesamtausgabe (verbatim im Abzug `gii_sgb11_auszug_010127.txt`): Vollzitat „zuletzt durch Artikel 3 des Gesetzes vom 22. Dezember 2026 (BGBl. 2026 I Nr. 438) geändert", Stand „Zuletzt geändert durch Art. 3 G v. 14.12.2026 I Nr. 383", Hinweis „Änderung durch **Art. 8 G v. 21.12.2026 I Nr. 433** textlich nachgewiesen, dokumentarisch noch nicht abschließend bearbeitet".[4]
- **Needles (ent-decoded, whitespace-kollabiert):** „84 und 86" **0×**, „sowie § 86" **1×** — exakt im §-66-Satz „für die Anlage der Mittel gelten die §§ 80, 83 Absatz 1 und 2 bis 4 **sowie § 86 des Vierten Buches** entsprechend" (**§ 66 SGB XI — Ausgleichsfonds**, Haushalts-/Rechnungswesen-Verweis). [unverified-Residuum: die finale BGBl-PDF war wegen 403-WAF nicht verbatim ablegbar — die Identifikation steht auf vier konsistenten Signalen (gii-Art.-8-Attribution, BR-Umnummerungszeile, staatsblick-Änderungstabelle, gii-Textzustand), verbatim-Nachhol-Abruf beim nächsten Browser-/Firecrawl-Fenster.]
- **PNOG-Nachreibe-Trigger (Readback #10, Folgetrigger 2):** die Hinweis-Zeile „dokumentarisch noch nicht abschließend bearbeitet" liegt im 01.01-Abzug **weiter vor** (beide Zeilen 433 + 438) → Nachreibe §§ 39/39b/45b weiterhin ausstehend, kein Datum.

## 3. Claims-Screening gegen den Korpus (content-ready/ + data/ + operations/)

| Needle | Treffer | Befund |
|---|---|---|
| `Ausgleichsfonds` | 0 | § 66 SGB XI wird nirgends behandelt |
| `84 und 86` | 0 | alte Verweisform nirgends zitiert |
| `Vierten Buch` / `SGB IV` | 0 | keine SGB-IV-Bezugnahmen im Korpus |
| `91a` (SGB V § 91a, finale Art. 7) | 0 | — |
| `220` | 2 (content-ready) / 3 (data) | **nicht** SGB V § 220: NRW.BANK-Darlehen „bis 220.000 €" + Eigenanteil-Beispiel „5.220 €" — inhaltlich unrelated |

→ **Keine Artikel-, Glossar- oder Datendatei-Aktion aus BGBl. I Nr. 433.**

## 4. Abgrenzung HiB (Nebenfund, für den Trigger-Plan)

Das **Hilfsmittelmodernisierungs- und Bürokratierückbaugesetz (HiB, BMG)** ist **nicht** Nr. 433: Kabinett 02.12.2026, Zuleitung an den Bundesrat am 18.12.2026 als **BR-Drucksache 753/26**, „Dem Bundesrat zugeleitet — noch nicht beraten", 1. Durchgang laut BMG-Timeline am **29.01.2027**, Inkrafttreten-Richtwert April/Mai 2027, Hilfsmittel-Regeln am Tag nach Verkündung; auf der BR-Tagesordnung vom 18.12. stand es nicht.[8][9][10] **Trigger:** bei HiB-Verkündung Re-Check der Hilfsmittel-Artikel gegen § 40 SGB XI (Inkontinenz-Präqualifizierung entfällt, bundesweiter Rahmenvertrag/Genehmigungsfreigrenzen, Hörhilfen-Vorabgenehmigung gestrichen) — Beträge nennt der Entwurf nicht, Freigrenze offen.

## Dateien (dieses Verzeichnis, alle 01.01.2027 abgerufen)

- `br_725_26_massgaben.pdf` (+ `.txt`, pdftotext -layout) — BR-Maßgaben, Umnummerungszeile, Inkrafttreten (verbatim-Basis)
- `staatsblick_338342_010127.html` — Artikel-Zuordnung + SGB-XI-Änderungsumfang
- `gii_sgb11_auszug_010127.txt` — Stand-Header + §-66-Satz verbatim
- (nicht abgelegt: `recht.bund.de/…/433`-Abrufe — 403-WAF, Fehlerseiten verworfen; gii-Gesamtausgabe 1,26 MB — Nachabruf jederzeit über die URL)

## Sources

[1] https://www.recht.bund.de/bgbl/1/2026/433/VO.html — BGBl. 2026 I Nr. 433 vom 29.12.2026 — Gesetz für Bürokratierückbau im Bereich des BMEL sowie in weiteren Bereichen (Ausfertigung 21.12.2026)
[2] https://www.bundesrat.de/SharedDocs/drucksachen/2026/0701-0800/725-26.pdf?__blob=publicationFile&v=2 — BR-Drucksache 725/26: Gesetzesbeschluss BT (10.12.2026, auf 21/9676) mit Maßgaben; Umnummerierung Art. 7-9 → 6-8; Art. 13 Inkrafttreten Tag nach Verkündung
[3] https://staatsblick.info/gesetze/338342 — Staatsblick: BT-Artikel 9 = Änderung des Elften Buches Sozialgesetzbuch — einzige Änderung 'die §§ 84 und 86' → 'sowie § 86'
[4] https://www.gesetze-im-internet.de/sgb_11/BJNR101500994.html — gii SGB XI Gesamtausgabe (Abruf 01.01.2027): Stand-Header nennt Art. 8 G v. 21.12.2026 I Nr. 433 textlich nachgewiesen; Textzustand § 66 = 'sowie § 86'
[5] https://www.bundestag.de/dokumente/textarchiv/2026/kw50-de-buerokratierueckbau-agrar-1238526 — BT-Textarchiv kw50: Gesetz am 10.12.2026 beschlossen (Ausschussfassung 21/9676)
[6] https://www.drweb.de/pflanzenschutz-sachkunde-fortbildung-sechs-jahre — Dr.Web 30.12.2026: 'am 29. Dezember im Bundesgesetzblatt erschienen und am Tag darauf in Kraft tritt' (Sekundär)
[7] https://bmleh.de/SharedDocs/Pressemitteilungen/DE/2026/133-buerokratieabbaugesetz.html — BMEL-PM: Bundesrat-Zustimmung 18.12.2026 zum Bürokratierückbaugesetz
[8] https://aok.de/pp/gesetz/hib — AOK-Gesetzstab: HiB-Timeline — Kabinett 02.12.2026, 1. Durchgang BR 29.01.2027, Inkrafttreten April 2027
[9] https://hilfsmittelverlag.de/meldung/bundeskabinett-beschliesst-hib-entwurf-hilfsmittelteil-weitgehend-wie-im-referentenentwurf — Hilfsmittelverlag 02.12.2026: HiB nicht auf BR-Tagesordnung 18.12.; Inkrafttreten Mai 2027 (BMG), Hilfsmittel-Regeln Tag nach Verkündung
[10] https://dserver.bundestag.de/brd/2026/0753-26.pdf — BR-Drucksache 753/26: HiB-Gesetzentwurf, Zuleitung 18.12.2026
