# Batch-Protokoll: EStRG-2027-Status-Check auf treppenlift-steuerlich-absetzen (16.12.2026)

**Trigger:** Gebuchter Zweitfund aus dem PNOG-Lauf 15.12. (launch-state): „treppenlift-steuerlich-absetzen trägt ‚Referentenentwurf' zum EStRG-2027 (Handwerkerleistungen 20→15 %) — anderes Gesetz, eigener Status-Trigger.“ Der Artikel versprach selbst: „Wir halten diesen Ratgeber nach einer Verabschiedung mit einem eigenen Quellencheck auf den neuen Stand“ — und „Mit einer Verabschiedung ist erfahrungsgemäß erst Ende des Jahres zu rechnen“ war genau jetzt fällig (16.12.2026).

## Prozessstand (alle Primärquellen live abgerufen 16.12.2026, Evidenz `research/evidence/estrg2027-161226/`)

| Schritt | Datum | Beleg |
|---|---|---|
| Referentenentwurf BMF | 18.08.2026 | BMF-Gesetzesvorhaben-Pfad `2026-08-18-EStReformG-2027` (Suchtreffer; Artikel-Claim bestätigt) |
| Kabinettsbeschluss | 02.09.2026 | bundesregierung.de „Kabinett: Einkommensteuerreform 2027“ |
| BR-Gesetzentwurf 507/26 | 04.09.2026 | bundesrat.de Beratungsvorgang (live): „bes. eilbedürftige Vorlage gem. Art. 76 Abs. 2 Satz 4 GG“ |
| BT-Gesetzentwurf 21/8235 | 28.09.2026 | DIP + dserver-PDF (1,4 MB, pdftotext) |
| 1. Beratung BT (PP 21/99, Überweisung) | 08.10.2026 | DIP Vorgangsablauf |
| 1. Durchgang BR: **Stellungnahme** (507/26(B)) | 16.10.2026 | bundesrat.de live: „Plenarberatung 16.10.26, 1069. Sitzung - TOP 22: Stellungnahme“ |
| Unterrichtung BR-Stellungnahme + Gegenäußerung | 28.10.2026 | BT-DS 21/8823 (DIP) |
| Anhörung Finanzausschuss | **04.11.2026** | bundestag.de Anhörungsseite (live): „Mittwoch, 4. November 2026, 11 bis 12.30 Uhr“ |
| **Stand 16.12.2026** | — | DIP: **Beratungsstand „Überwiesen“**, letzter Vorgangsschritt 28.10.2026 — **keine Beschlussempfehlung, keine 2./3. Lesung, nicht verabschiedet, nicht im BGBl** |

**Entwurfswerte verbatim aus 21/8235 (PDF-S. §-Text):** „Für die Inanspruchnahme von Handwerkerleistungen für Renovierungs-, Erhaltungs- und Modernisierungsmaßnahmen ermäßigt sich die tarifliche Einkommensteuer, vermindert um die sonstigen Steuerermäßigungen, auf Antrag um **15 Prozent** der Aufwendungen des Steuerpflichtigen, höchstens jedoch um **900 Euro**.“ + Inkrafttreten-Artikel: „Dieses Gesetz tritt vorbehaltlich des Absatzes 2 am **1. Januar 2027** in Kraft.“ Problem/Ziel: „…von 20 Prozent auf 15 Prozent und der Höchstbetrag von 1 200 Euro auf 900 Euro reduziert.“

**Zustimmungsbedürftigkeit:** DIP-Vorgang (338787): „Ja, laut Gesetzentwurf (Drs 507/26 (bes.eilbed.))“ — nach BT-Passage wäre BR-Zustimmung nötig.

**Fehlgriff-Absicherung (Lektion):** Die Beschlussempfehlung **21/9139 (11.11.2026)** ist **NICHT das EStRG-2027** — Cover-Check: „Beschlussempfehlung und Bericht des Finanzausschusses … zu dem Gesetzentwurf der Bundesregierung – Drucksache 21/8283 – Entwurf eines **Jahressteuergesetzes 2026**“. Ein Suchtreffer eines Tracker-Portals hatte 21/9139 EStRG-Kontext suggeriert; Cover-PDF-Verifikation entlarvt die Zuordnung. Beleg: `btd_21-9139_cover_161226.txt`.

**Konsolidierter Gesetzestext unverändert:** gii § 35a EStG (16.12.): „…auf Antrag um 20 Prozent der Aufwendungen des Steuerpflichtigen, höchstens jedoch um 1 200 Euro“ — VZ-2026-Werte des Artikels bleiben maßgeblich (gii-Konsolidierung zeigt Änderungen erst zum Inkrafttreten; hier ohnehin nicht verabschiedet).

## Änderungen am Artikel (content-ready/treppenlift-steuerlich-absetzen.json, +30/−10)

1. Reform-Sektion P1: Referentenentwurf-Fassung → Gesetzentwurf 21/8235 mit wörtlichem Zitat (15 Prozent/900 Euro), Quelle [5].
2. Reform-Sektion P2: Status-Absatz neu — „Verabschiedet ist das Gesetz damit noch nicht (Stand: 16. Dezember 2026)“, 1. Beratung 08.10., Anhörung 04.11. [6][8], „überwiesen“ [6], zustimmungsbedürftig + BR-Stellungnahme 16.10. [7]; Versprechen „eigenen Quellencheck nach Verabschiedung“ bleibt.
3. Grenzen-Bullet: „nur ein Referentenentwurf“ → „ein noch nicht verabschiedeter Gesetzentwurf … (Stand: 16. Dezember 2026)“ [6].
4. FAQ „Was ändert sich 2027…“: Gesetzentwurf-Stand + Anhörung, kein „Bisher nur ein Plan“ mehr.
5. Transparenz: Prüfdatum 26.10. → „zuletzt am 16. Dezember 2026“.
6. Bild-Caption: „Stand 26.10.2026“ → „Stand 16.12.2026“ (SVG selbst unverändert — Werte 20 %/1.200 € für VZ 2026 korrekt und heute gegen gii re-verifiziert).
7. Quellen: 4 Altquellen heute alle re-verifiziert (gii § 35a Needle, gii § 33 Needle „zumutbare Belastung“ ×3, Finanztip ×2 HTTP 200 + Key-Needles) → checked_at 2026-12-16; **+4 Prozessquellen [5] BT-DS 21/8235 PDF, [6] DIP-Vorgang 338787, [7] Bundesrat 507/26, [8] BT-Anhörung** — alle 16.12. live.
8. Status-Feld unverändert `editorial-reviewed-preview` (Renderer-Gate).

## Gates

- `research/apply_estrg2027_161226.py`: String-Replace mit 1×-Anchors, JSON-Validation VOR Write (erster Lauf fing eine doppelte `image`-Zeile ab — kein Schreibfehler auf Disk).
- `research/verify_steuer_estrg2027_161226.py` **ALL PASS**: 10 Status-Needles im LAUNCH-Built, Absenzen 0× („Referentenentwurf“, „18. August 2026“, „erfahrungsgemäß“, „Ende des Jahres zu rechnen“), 8 Quellen alle geprüft 16.12., `Quellenstand: 2026-12-16`, 61 Sups inkl. Anker 5–8, Coverage 40 Blöcke (paragraphs/bullets/table/paragraphs_after/FAQ-answers), robots index,follow.
- `npm run build` + `npm run build:launch` OK; `test_site` PASS (75 Seiten, 69 locs, XML valid); `test_articles` PASS (47 Artikel); `test_cross_links` PASS (47/29, keine Cluster-Verstöße); `test_titles_meta` PASS (0 Verletzungen); `research/test_llms_full.py` PASS (194, Korpus 854.381 chars — Duration-Gate frisch regeneriert).
- `npm run test:measurement` OK; `npm run test:consent` **22 passed**; `npm run test:partner` ALL PASS.
- Mobile 390 px (`research/check_mobile_steuer_estrg_161226.mjs`): **0 px Overflow**, 8 Quellen-li, Reform-Heading, 6 FAQ-details, 9 Sup-Anker auf 5–8; Vision-Check Quellen-Screenshot: Einträge 1–6 vollständig lesbar, alle „geprüft 2026-12-16“, keine Abschneidungen (7–8 per DOM-Count/HTML abgesichert).

## Nächste Trigger

1. **BT 2./3. Lesung** (Beschlussempfehlung des Finanzausschusses erscheint als neue BT-DS) → Status-Absatz + FAQ auf „beschlossen“ heben, gegen die finale Fassung (ggf. Änderungen am §-35a-Teil) re-verifizieren.
2. **BR-Zustimmung** danach (zustimmungsbedürftig) — Warteschritt-Doku.
3. **BGBl-Verkündung** → gii-Konsolidierung prüfen (§ 35a zeigt dann 15 %/900 € ab VZ 2027), Artikel-Refresh mit eigenem Quellencheck (Artikel-Versprechen).
4. Falls **nicht bis Jahresende verabschiedet**: Stand-Datierung im nächsten Fenster prüfen; „Stand: 16. Dezember 2026“ ist ein echtes Datum, kein Auto-Bump.
