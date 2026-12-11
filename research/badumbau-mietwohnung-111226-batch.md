# Badumbau-Mietwohnung — Batch-Protokoll (11.12.2026)

## Briefing und SERP-Gate

- **Portfolio-Gap:** 45 Artikel ohne Mieter-Journey für den Badumbau. Vermieter-/Mietwohnungs-Mentions nur als Randnotizen (wanne-zur-dusche 0x Vermieter, badumbau-kosten 0x, badumbau-angebote-vergleichen 0x, bad-umbau-barrierefrei 4x, bodengleiche-dusche-altbau 3x) — analog zur kurvige-Treppe-Situation vor deren Artikel (12x Randnotiz, kein Artikel).
- **GSC-Trigger-los, aber Traffic-Phase-Erweiterung:** Badumbau-Head-Term mit erstem Imp-Plus (2→4) im 11.12-Fenster; Kalibrierband 2796d83 ohne Zweitlisting (kein Content-Eingriff am Head-Term gerechtfertigt, siehe GSC-Daily 11.12).
- **SERP (11.12, web_search-Backend):** pflegedusch.de (Musterbrief + 4.180-€-Claim ohne Auflösung der Grenzen, Vendor), pflege.net („Vermieter nicht zur Kostenbeteiligung verpflichtet" — korrekt, aber ohne Routen/Kombinationsregel), pflegebad24, anwalt.de, deutsche-bundesgesetze + gii § 554 direkt auf #2. Kein Wettbewerber trägt die KfW-159-Mieter-Elegibilität oder die Kombinationsregel (Badumbau-Pflegekasse + Lift-KfW-Kredit). Eigene Wette: verifizierte Gesetzestexte + 3-Routen-Matrix + Zustimmungs-Checkliste statt Musterbrief-Konkurrenz.
- **Kannibalisierungs-Gate:** Intent-distinct zu badumbau-kosten (Preise), wanne-zur-dusche (Projektumfang), bodengleiche-dusche-altbau (Technik-Grenzen), badumbau-angebote-vergleichen (Angebotsvergleich). Kein Cluster-Regex-Konflikt: `badumbau-mietwohnung` matcht is_bad (`bad` in slug).

## Quellen (alle verbatim verifiziert 11.12.2026, Evidence: research/evidence/badumbau-mietwohnung-111226/)

1. § 554 BGB (gii) — Anspruch-Wortlaut, Unzumutbarkeits-Schranke, besondere Sicherheit, Nichtabbedingbarkeit. 4 Needles PASS.
2. § 555c BGB (gii) — Ankündigung 3 Monate vorher in Textform + Pflichtangaben (Art/Umfang/Beginn/Dauer/Mieterhöhung).
3. § 555d BGB (gii) — Duldungspflicht, Härte-Ausnahme, Textform-Einwandfrist (Monatsende nach Zugang).
4. § 555f BGB (gii) — Vereinbarungen (Durchführung, Gewährleistung, künftige Miete).
5. § 40 SGB XI (gii) — Abs. 4 subsidiär, 4 180/16 720 Euro (fresh re-verified; protected-space-Trap: Whitespace-Kollaps vor Needle-Suche).
6. KfW 159 (Produktseite, UTF-8!) — „Privatpersonen (Eigentümer/innen und Mieter/innen, unabhängig vom Alter)" + Kombinationsregel im Wortlaut.

**Echo-Korrektur (wichtigster Mehrwert):** Es gibt KEINE §-554a/Zustimmungsfiktion im konsolidierten BGB — gii-Inhaltsindex zeigt § 554 direkt gefolgt von § 555 (§ 554a 404 nach Retry + Index-Verifikation, research/verify_badumbau_mietwohnung_pass4_111226.py). Artikel formuliert „keine automatische Zustimmung nach Wartefrist" als geprüften Fakt statt Portal-Echo.

**Encoding-Lektionen:** gii-Seiten = Entities im Body + ISO-8859-1-Bytes im Boilerplate → latin-1-Decoding; KfW-Seite = UTF-8 → latin-1-Decoding mojibakt die Needles. Erste Pass mit errors=replace lieferte inkonsistente Sichtbarkeit — finaler Pull je Seite mit korrektem Encoding (verify_..._final/kfw-Scripte).

## Gates (alle PASS)

- Coverage-Gate (JSON-vs-HTML, alle Keys inkl. table/paragraphs_after/bullets/FAQ): 0 FAILS (research/verify_mietwohnung_coverage_111226.py)
- SVG-Gate: viewBox 980x660, 6 Rechtecke, 35 Texte — inside-viewBox + Paar-Overlap + Text-Containment PASS (research/verify_svg_mietwohnung_111226.mjs) + Vision 2x sauber (mobile_figure + table; Tabellen-Elementshot 580px = .table-scroll min-width-Muster wie im Schwesterartikel, kein Defekt)
- Mobile 390px: 22 Checks ALL PASS, 0 Overflow, 0 optionale Requests, Early-CTA (#abschnitt-6) + specialMap-Ziel + 4 Inline-Links (absolut!) + Cross-Slots vorn + SVG natural 980x660 (research/verify_mietwohnung_mobile_111226.mjs; 2 initiale False-FAILs = Test-Fehler: case-sensitives Regex, relative-vs-absolute hrefs — Skript korrigiert)
- npm test EXIT 0 (Build x3, test_site 74 Seiten, test_articles 46-Pin, test_cross_links 46/29, test_titles_meta 0 Verletzungen, test_llms_full 190/0, measurement, consent, partner ALL PASS)

## Citability-Baseline (scorer-eigene BS4-Merge-Extraktion)

**Ø 37.9** — 16 Blöcke (1C/10D/5F), Optimal-Range 134–167W: 0. Vergleich: kurvige-Treppe-Baseline vor Rewrite 30.8 (32 Bloecke) → nach Rewrite 47.9. Schwachstellen: sd 0 in den Gesetzes-Wortlaut-Blöcken (Zahlen im DE-Format „4.180" treffen offenbar nicht die Scorer-Regex —Kalibrier-Artefakt wie ABQ-„Was"-Bug), sr 2 bei langen Wortlaut-Blöcken. Citability-Rewrite auf ~48 bleibt als eigener Folge-Lauf (etabliertes kurvige-Muster), Re-Baseline nötig nach Tooling-Änderung.

## Cross-Links

- Artikel-Intern: [angebote-vergleichen, wanne-zur-dusche] Front, bad-umbau-barrierefrei Pool-Fill.
- Inbound: wanne-zur-dusche Front-Position 2, bad-umbau-barrierefrei Front-Position 2 (je cap-3-safe: Hosts hatten vorher 1 bzw. 1 Front-Einträge), + Pool-Erscheinungen. Early-CTA: wohnumfeldverbesserung-beantragen (specialMap), Checklisten-Anker #abschnitt-6.
- **Fix nebenbei entdeckt:** a04fb63 hinterließ hausnotruf-angehoerige-einrichten mit 4 Cross-Zielen — der lokale Gate (genau-3 + alle-Ziele) war bei HEAD strukturell rot; CI führt den Gate nicht (nur test_site/test_articles/test_partner). Fix: angehoerige auf 3 Ziele (kuendigen bleibt Front), mobil-gps als zweiten Front-Slot auf alarm-ablauf (hatte nur 1 Inbound behalten). test_cross_links PASS danach.

## Titel-Meta-Lektion

Rendered Title = JSON-Title + „ — ZuhauseBleiben Kompass" (26 Zeichen): JSON-Title darf nur ≤39 Zeichen sein (Gate-Verletzung im ersten Lauf, korrigiert auf „Badumbau in der Mietwohnung: Zustimmung").

## Nächste Schritte

1. Push + CI + Live-Readback (Neuer Slug 404-poll bis 200) + IndexNow-Submit (neue URL + aktualisierte Hosts wanne/bad-umbau/alarm-ablauf/angehoerige).
2. Citability-Rewrite des Artikels als eigener Lauf (+10-Gate gegen Baseline 37.9).
3. GSC-Beobachtung: Badumbau-Head-Term-Imps (4) und qp-Zuordnung des neuen Slugs; Malteser-Cluster weiter beobachten (keine Content-Aktion, GSC-Daily 11.12 bleibt maßgeblich).
