# Batch-Protokoll: 49. Ratgeber treppenlift-wartung-kosten (25.12.2026)

## Auslöser (GSC-geführt)
- gsc-daily 25.12 (Fenster 15.–23.12.): **neue Query „treppenlift wartung kosten“** (1 Imp/Pos 97 im 9-Tage-Fenster, **60d-Sicht 64–66 Imp**), gemappt auf /treppenlift-kosten.html.
- site:-Check: **keine dedizierte Wartungs-URL** der Domain existiert (Content-Gap hart).
- SERP-Check 25.12 (gsc-daily + eigener web_search-Lauf): Top-Organik = dedizierte Wartungsseiten (regional-treppenlift, pflege-panorama, treppenliftvergleichsportal, pflege.net, heimsicher, pflegeanteil, pflegeleitstern) mit durchgehend demselben Quadrupel: **Kosten 100–400 €/Jahr bzw. 150–300 €/Termin + Intervall 1×/Jahr + keine gesetzliche Pflicht privat, aber Garantiebedingung + Akku-/Steuer-Layer.**
- Topic-Gate „Wartung (post-purchase)“ war im 26.10-Batch dokumentiert als valides Thema; damalige Wahl fiel auf schmale Treppe (kaufnäher). Die frische GSC-Quelle (60d 64–66) ist die stärkste Cluster-Erweiterungsbasis seit dem Hausnotruf-Briefing 47.

## Verbesserung gegenüber der Konkurrenz
1. **Ehrliche Quellen-Framings:** Alle Beträge im Wortlaut der zitierten Seite mit Attribution (Tabelle Sektion 1), explizit „keine Marktmittelwerte und kein Angebot“ — die Konkurrenz nennt dieselben Zahlen als bare Marktdaten.
2. **Wartungsvertrags-Prüfliste** (Inhaltscheck heimsicher + VZ-Regelungen + VZ-Umfrage-„Abzocke“-Kontext) als Entscheidungshilfe.
3. **Posten-Trennung** Inspektion/Strom/Akku/Reparatur statt einer Gesamtzahl.
4. **§ 35a-Layer mit live verifiziertem Gesetzestext** (25.12) inkl. Reform-Status (15 %/900 € nicht beschlossen) mit Verweis auf steuerlich-absetzen.
5. **§ 40 SGB XI-Abgrenzung** für die Pflegekassen-Frage (Zuschuss richtet sich auf wohnumfeldverbessernde Maßnahmen, 4 180 € je Maßnahme; keine Wartungs-Bezuschussregelung gefunden — Portal-Echo dazu mit Attribution).
6. Konsistenz mit dem eigenen Kostenmodell (260/180 € als Rechenannahmen, kein Widerspruch zu treppenlift-kosten).

## Quellen (13, alle live verbatim am 25.12.2026 geprüft)
Ledger `research/wartung-251226-ledger.json`, **37/37 Zitate verbatim** (Gate `research/verify_wartung_quotes_251226.py`). Evidenz-HTMLs + Umfrage-PDF in `research/evidence/wartung-251226/`.

**Quellen-Fund bei der Re-Verifikation (Beleg für „Portal-Echo veraltet“-Risiko):** treppenliftwissen trägt die 150–300-€-Inspektionszahl **nicht mehr** (Seite geändert, Zahl gestrichen) — sie wurde deshalb NICHT aus treppenliftwissen zitiert; die 150–300-Richtwerte stammen jetzt von ts-treppenlifte (Händler), heimsicher, regional-treppenlift, pflege-panorama und vergleichsportal. § 35a Abs. 3 trägt „Renovierungs-, Erhaltungs- und Modernisierungsmaßnahmen“ (konsistent mit dem steuerlich-absetzen-Bestand, kein Defekt).

## Article-Struktur
12 Sektionen (inkl. 2 Tabellen mit Notes, Checkliste, Grenzen-Sektion), 6 FAQs, 13 Quellen, 1 SVG-Redaktionsgrafik (KI-Illustration gekennzeichnet). Title 38 chars („Treppenlift-Wartung: Kosten, Intervall“) + Suffix 26 = 64 ≤ 65. Sie-Ansprache; Du-Zitate nur innerhalb wörtlicher Zitate (pflegeanteil schreibt Du-Form).

## Gates (alle lokal auf diesem Stand)
- **Quotes-Gate:** `verify_wartung_quotes_251226.py` — 37/37 PASS (1 FAIL in Erstlauf: Abzocke-Quote gehört zur VZ-Umfrage-Auswertung [13], nicht zur VZ-Ratgeber-Seite [6] — Quelle korrigiert, Quote umgehängt).
- **Content-Support-Gate:** `verify_wartung_content_251226.py` — ALL PASS (72-String JSON-vs-HTML-Coverage inkl. Tabellen/Notes/Bullets, FAQ-Coverage, Anker 1–12, TOC-Hälften start="7" bei 12 Sektionen, 13 Quellen + Sups 1–13, Bild-Asset + XML, Early-CTA firmen-vergleich, cross-links Front-Position auf treppenlift-kosten, llms-Eintrag, llms-full 6 Dauer-Asserts, RSS 49 Items, Sitemap 71 locs, JSON-LD, 5 Absenzen, Partner-Marker 0×, Related im lift-Cluster).
- **SVG-Geometrie + Mobile:** `verify_wartung_svg_mobile_251226.mjs` — PASS (38 Items 0 out-of-viewBox, 0 Rect-/Text-Overlaps nach Hintergrund-Filter, Mobile 390: 0 px Overflow, imgH 227 px mit lokal gerouteten Assets, FAQ per textContent, Tabellen-Scroll, TOC 2 Hälften, Related = 3 lift-Ziele). Vision-Prüfung beider Screenshots sauber (4 Blöcke lesbar, Badges korrekt, keine Schnittfehler).
- **npm test:** EXIT 0 (49 Artikel, Partner A–F ALL PASS, llms-Dauer-Gate, Consent, cross_links, titles).
- **Citability-Baseline (BS4-Merge, scorerpath):** Ø **42.0** über 22 Blöcke (16 D / 3 C / 3 F, 4 Blöcke im 134–167-W-Fenster). In der Familie neuer Artikel (Briefing 47: 43.8). Potential für einen Citability-Rewrite als spätere Einheit (Hebel: Frage-Opener, Blocklängen 134–167).

## Verdrahtung (same-commit)
- `article-renderer.mjs`: specialMap +1 (wartung → firmen-vergleich, „Angebote mit Wartungskosten vergleichen“), INLINE_LINK_HREFS +6 (/treppenlift-kosten, -eigentumswohnung-weg, -aussentreppen-aussenlift, -steuerlich-absetzen, -mieten-oder-kaufen, -unserioese-anbieter).
- `research/llms-txt.py`: SUMMARIES +1, SECTION_MAP Treppenlift +1 (49 Artikel).
- `data/cross-links.json`: treppenlift-kosten Related-Liste Front-Slot wartung (kurvige/maximalgewicht bleiben; mieten-oder-kaufen aus der Cross-Liste gefallen — bleibt über Pool/Prosa erreichbar), rationale +1.
- `test_articles.py`: 48 → 49.

## Grenzen
Alle Kostenangaben sind Portal-/Händlerangaben mit Abrufdatum, keine Marktmittelwerte; keine Rechts-/Steuerberatung; keine Garantie-, Förder- oder Ranking-Zusagen. Pflegekassen-Antwort als Quellen-Check formuliert („nicht gefunden“ + Portal-Echo), keine Einzelfall-Absage.

## Offene Folge-Einheiten
1. Nach Push: CI-Wait + Live-Readback (Artikel 200, robots, Needles, Related auf treppenlift-kosten, Sitemap 71) + IndexNow ×2 (Artikel + Homepage).
2. Citability-Rewrite des neuen Artikels (optional, +10-Gate) — niedrige Priorität.
3. GSC-Messband ab nächstem Fenster: qp-Zeile „treppenlift wartung kosten“ (mappt sie weiter auf treppenlift-kosten oder wandert die neue URL hoch?).
4. GSC-UI-Index-Diagnose (Betreiber-Login) weiterhin der engste Analytik-Engpass — auch für diesen Artikel relevant (Indexierungs-Status junger Seiten).

## Nachtrag: Band-/SERP-Recheck 29.12.2026 (gsc-daily Rec 3, Wartungs-Cluster 4. Steigerung 8 Imp)

**Auslöser:** gsc-daily 29.12 (Fenster 19.–27.12.) Handover an den Content-Cron: Terminband auf SERP-Konsens „ca. 100–300 €" verbreitern, prominentes Jahresrichtwert 150–300 statt 200–300 framen, ProLift-Servicepakete 30–130 €/Monat als neues SERP-Element prüfen. Die Queries ranken auf /treppenlift-kosten.html (Pos 85–99), die Bänder stehen in diesem Artikel.

**Edits (content-ready/treppenlift-wartung-kosten.json):**
- Intro: Jahresrichtwerte „meist 150 bis 300 Euro" ([3][7]) + Gesamtspanne 100–400 ([5]) getrennt vom Terminband: „Je Termin nennt Regional-Treppenlift als Richtwert 150 bis 300 Euro, das Treppenliftvergleichsportal etwa 100 bis 300 Euro.[1][2]" — die alte Formulierung attributierte „je Termin meist 150 bis 300" auf [2][3][7], die eigentlich Jahresbänder tragen (Attributionsfehler korrigiert).
- Sektion 1: Terminband-Sentence umgestellt (Regional 150–300, TVP 100–300), Jahresrichtwert-Schicht ergänzt; ProLift-Sentence „30 bis 130 Euro monatlich je Paket" [14] angehängt.
- Tabelle: 2 Zeilen neu (Regional [1] verbatim, ProLift [14] verbatim), Note mit getrennten Abrufdaten 25.12./29.12.
- FAQ „pro Jahr": Termin-Layer ergänzt.
- Prüfstand/Grenzen: Recheck-Datum 29.12. ergänzt; [1] und [2] checked_at → 2026-12-29 (echter Re-Fetch + Quote-Befund), neue Quelle [14] ProLift.
- SVG unverändert: Block 3 trägt Jahresbänder („meist 150–300 € im Jahr", „Spanne 100–400") — bleibt exakt konsistent mit der Prosa; kein Nummern-Edit nötig.

**Quellenlage:** TVP Recheck 29.12 verbatim („einzeln etwa 100 bis 300 €", „Aktualisiert am 19. Dezember 2026" — gsc-Angabe bestätigt); Regional-Terminband 29.12 verbatim („Ein Termin kostet als Richtwert 150 bis 300 €" — die vom gsc dokumentierte Termin/Jahr-Inkonsistenz der Quelle bleibt in unserer Prosa sauber getrennt); ProLift 29.12 verbatim („je nach Paket zwischen 30 und 130 Euro monatlich"). **pflege.net NICHT zitiert:** 403 Bot-Wall an Datacenter-Egress in 2 UA-Varianten (Safari/Firefox), Browser-Route im Cron geblockt — Link nicht verstorben, Recheck in residential-Kontext offen.

**Gates (alle lokal PASS):** neues Quote-Gate `verify_wartung_band_291226.py` 4/4 (Ledger `wartung-band-291226-ledger.json`, Evidenz `research/evidence/wartung-band-291226/`); altes Quote-Gate 37/37 (unberührte Zitate); Content-Gate ALL PASS (14 Quellen, Sups 1–14, RSS 50, Sitemap 72 — Konstanten aktualisiert); SVG+Mobile PASS; npm test EXIT 0. Stale-Needle im Live-Readback `verify_wartung_live_251226.py` korrigiert („Hinzu kommen…" war nie im Artikel — Ledger-Zitat statt Artikel-Wortlaut) + ProLift-Needle aufgenommen.
