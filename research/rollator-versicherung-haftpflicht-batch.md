# Batch-Protokoll: Rollator Versicherung/Haftpflicht (44. Ratgeber) — 2026-11-30

## SERP-Gate-Entscheidung (Kandidatenliste laut Auftrag)

1. **„Hausnotruf kündigen Vorlage/Regeln" — VERWORFEN (eigener Bestand):** `hausnotruf-kuendigen.json` ist bereits live (`dist/hausnotruf-kuendigen.html`, llms.txt-Eintrag „Hausnotruf kündigen nach BGB-Wortlaut: Widerruf (14 Tage), gesetzliche Grenzen für Laufzeit und Frist (§ 309 Nr. 9), Kündigungsbutton beim Online-Abschluss (§ 312k), Todesfall (§ 1922)"). Thema nicht „fehlend".
2. **„Treppenlift bestätigt aber dann Einbau: Ablauf" — VERWORFEN (SERP dicht):** 3 Queries (30.11.): 10/10 Treffer mit exakt diesem Intent, mehrere frische editoriale Ratgeber (treppenliftwissen „Treppenlift-Einbau: Ablauf, Dauer, Abnahme (2026)", regional-treppenlift „Treppenlift Ablauf: vom ersten Anruf bis zur ersten Fahrt", Stand November 2026, traplifts.com „Lieferzeit und Einbau Schritt für Schritt", aktualisiert 31.10.2026) plus 5 Anbieter-Seiten (Lifta ×2, Sanimed, ProLift, trittfrei) mit Tag-1-bis-10-Zeitstrahlen. Zusätzlich Kannibalisierungsrisiko mit `treppenlift-aufmass-termin` (Montage-Dauern, Vorbereitung, Ablauf bereits belegt).
3. **„Rollator Versicherung/Haftpflicht" — GEWÄHLT (SERP-Lücke belegt):** 3 Queries (30.11.): keine dedizierte neutrale Verbraucherseite. Fragmentiert: test.de (11/2014, 12 Jahre alt, Paywall), Makler-/Anwaltsseiten (anwalt.de E-Roller, schnittker, rechtsanwalt24 — Interessenkonflikt), E-Rollstuhl-/E-Mobil-Fokus ohne Rollator-Alltagsfall (rehamed, seniorenmobil, freyou, enableme), Kassen-Kostenbeiträge ohne Versicherungswinkel (pflegekompass, NDR, alavita). Nächste Frage („geliehener Rollator versichert?") hat genau einen Portal-Treffer (seniorenportal.de). Eigener Bestand: 0 Coverage (grep „versicherung" im Rollator-Artikel = nur Quellen-URLs). Kaufnah: Frage trifft direkt nach Kauf/Erstversorgung auf.

## Artikel

- `content-ready/rollator-versicherung-haftpflicht.json` — 9 Abschnitte, 6 FAQs, 16 Quellen, Tabelle (5 Fall-Zeilen), Checkliste (10 Bullets), ~1.600 Wörter. AEO-Lead: „Für einen gewöhnlichen Rollator ohne Motor gibt es keine Versicherungspflicht" + 6-km/h-Grenze als Satz 2.
- Kernbefunde: PflVG-„Fahrzeug"-Begriff erfasst nur Kfz >6 km/h (§ 1a Abs. 1 Nr. 1a wörtlich „übersteigt"); StVG § 1 Abs. 2 Maschinenkraft-Definition; Privathaftpflicht-Mechanik (prüfen/abwehren/zahlen, VZ Stand 07.10.2026); Leihe § 33 Abs. 5 SGB V + NDR; Zuzahlung 5/10 € (§ 61 SGB V, Stand 2026) mit datierter Vorlauf-Notiz 7,50/15 € ab 01.01.2027 (BGBl. 2026 I Nr. 228, Art. 1 Nr. 23 + Art. 8 Abs. 2 — heute frisch aus dem Regelungstext-PDF verbatim); Tariffrage beim geliehenen Rollator (seniorenportal verbatim); Hausrat/Außenversicherung bei Diebstahl (Manfred-Sauer-Stiftung-Portal, 01.06.2026, mit eigener anwalt.de-Quellenangabe); E-Fall: Kfz-Haftpflicht-Pflicht + Versicherungskennzeichen + Verkehrsjahr 1. März–Februar (FZV § 52 verbatim) + Kennzeichnungstafel (FZV § 4 Abs. 4).
- Ehrlichkeits-Marker: § 33 SGB V regelt Verlust/Beschädigung des Leih-Geräts NICHT (Absenz 2× skriptgeprüft) → Klärungsempfehlung statt Behauptung; VZ-Grundlagenseite nennt Rollator 0× (Bedingungsfrage daher mit Seniorenportal/REHAMED belegt); ADAC nennt Rollator nur als Zubehör (Rollator-Halter); Zero-Arithmetik (alle Zahlen wörtliche Gesetzes-/Quellenangaben); keine Versicherer-Namen, keine Marktpreise, 0 Partner-Marker, 0 KfW.

## Verifikation

- **Quote-Gate 39/39** (`research/verify_rollator_versicherung_301126.py` + `research/rollator-versicherung-301126-ledger.json`): 29 Verbatim über 11 Evidenz-Dateien (6 Gesetze inkl. FZV 2023 neu als fzv_2023-Slug gefunden nach fzv_2011-404; BGBl-PDF via Browser-Session-Fetch, curl 403) + 7 Absenzen + 1 Zero-Arithmetik-Note. Dehyphenation/Soft-Hyphen/Strip-Artefakt-Norm wie Batch 32.
- Fetch: `research/fetch_rollator_versicherung_301126.sh` (14/16 direkt 200; fzv_2011 404 → fzv_2023; recht.bund.de 403 → Browser in-page fetch 200, 734 KB PDF, pdftotext). Impressum-Checks (Browser): seniorenportal = Iftra GmbH („Wir sind keine Pflegeeinrichtung"), der-querschnitt = Informationsportal der Manfred-Sauer-Stiftung.
- **Content-Gate 128/128** (`research/verify_rollator_versicherung_content_301126.py`, LAUNCH-dist): robots, Title 36+25=61 ≤ 65, Desc ≤ 160, H1, 2 Leads, 16 Kernwordlaute, 9 Abschnitte, Tabelle + Note, 10 Bullets, 6 FAQs, Quellen-Anker 1–16 + „geprüft 2026-11-30", Zitier-Integrität (jede Quelle zitiert, max [16]), Related-Reihenfolge (3, cross-first), Early-CTA „Rollator richtig auswählen" → rollator-auswahl-passform-kosten + checklist_top → #abschnitt-8, KI-Caption, JSON-LD 3 Typen, 15 Absenzen (0 Partner/sponsored/awin/Versicherer/4.180/KfW/Euro-pro-Monat/du).
- **SVG-Gate 0 Issues** (`research/verify_rollator_versicherung_svg_301126.mjs`): 36 Elemente, getBBox 0 Overflows, Pairwise Text-Text 0, BOX-BOX 0, Chip-Escapes 0; Vision 2× sauber (Screenshot `svg-vollansicht.png`, Viewport-Lektion: 1100er-Viewport schnitt die 1180er-Karte rechts ab → 1240er).
- **Mobile 390 px 0 px Overflow** (`research/verify_rollator_versicherung_mobile_301126.py`): Tabelle 346 px im Scroll-Container, imgH 189 px, 6 FAQs, 16 Quellen, 3 Related, beide CTAs korrekt; Asset-Route auf lokale dist (Batch-33-Lektion befolgt). Desktop-Sichtkontrolle 2 Screenshots sauber.
- `npm test` EXIT 0 (build PREVIEW + LAUNCH, test_site, test_articles 44, cross_links 44, titles_meta 0 Verletzungen, measurement, Playwright-Consent 22 passed, Partner A–F ALL PASS), `verify_checklists_build` ALL PASS (RSS 44, Sitemap 65 Seiten/9 Checklisten-URLs), Artikel in llms.txt/sitemap/rss je 1×.

## Renderer/Config (44. Ratgeber)

- isCare trifft via `rollator`-Präfix automatisch (keine Regex-Änderung). specialMap +1 („Rollator richtig auswählen" → rollator-auswahl-passform-kosten). cross-links links + rationale +1 (rollator-auswahl, hilfsmittel-pflegekasse, pflegegrad-antrag — care-intern). llms SUMMARIES + SECTION_MAP („Pflegegrad, Hilfsmittel und Sicherheit") +1. Counter: test_articles 43→44, RSS 43→44. Partner A3 unverändert (≥38 greift nicht).

## Commit-Slicing (Parallelbetrieb)

Parallel lief ein Subagent an `treppenlift-mieten-oder-kaufen` (uncommittete Edits im selben Worktree). Mein Commit enthält daher NUR eigene Dateien plus chirurgisch gestagete Shared-File-Edits: HEAD + eigene Änderung je Datei (Renderer-specialMap-Eintrag, Cross-Links-Entry, llms-SUMMARIES/SECTION_MAP, Counter 42→43 auf dem committeten Baum = 43 Artikel). Deren Worktree-Edits (Counter 43→44, deren specialMap/Cross-Links/llms-Einträge) bleiben uncommittet und landen im eigenen Commit des Parallel-Subagenten; beide Bäume sind je für sich CI-konsistent. dist wird nicht committed (CI baut selbst).

## Refresh-Trigger

- § 61 SGB V hart datiert: **am 01.01.2027** Zuzahlungs-Werte im Abschnitt „Geliehener Rollator" auf 7,50/15 € umstellen (Vorlauf-Formulierung → Gegenwartsform), Gate „treten am 1. Januar 2027 in Kraft" bewusst als Datumspflege-Hook.
- FZV § 52 Abs. 1 Kennzeichen-Farbcycle („Verkehrsjahr 2026 …") bei Änderungen prüfen; PflVG/StVG nur bei Reform.
- VZ-Privathaftpflicht-Seite (Stand 07.10.2026) beim nächsten Versicherungsthemen-Durchlauf re-prüfen; seniorenportal/REHAMED/inshared sind Portal-/Anbieterangaben — bei Ausfall der Seiten die Bedingungsfrage-Belege neu ziehen.
- Der-Querschnitt-Artikel (01.06.2026) zitier-stark datiert; bei Hausrat-Reformen (Außenversicherung) refreshen.

## Verwerfungen

- „Rollator Versicherung" als Care-CTA-Ziel-Änderung: kein neuer Partner-Placement (Care-Cluster hat aktive Placements nur auf hausnotruf-kosten-anbieter-vergleich) — Absenz im Content-Gate gehärtet.
- test.de-2014-Diebstahl-Angaben bewusst NICHT übernommen (Paywall + 12 Jahre alt, kein frisch abrufbarer Wortlaut); mobil-bleiben-Prämienangaben (58/73,40 €) bewusst NICHT übernommen (Marktpreise ohne frische Primärquelle, Interessenkonflikt Vermittler).
