# Batch 8 (01.12.2026): bad-umbau-barrierefrei — GSC-Query-Kalibrierung (Empfehlungen 2+5 aus gsc-daily.md, 01.12.2026)

## Anlass
gsc-daily.md erster Eintrag (Fenster 21.-29.11.2026, 24 Queries, 0 Clicks). Empfehlung 2: „wie plane ich
ein barrierefreies badezimmer?" (GSC Pos 5 auf /bad-umbau-barrierefrei.html, Live-SERP Top 8 ohne uns —
volatil, verteidigen). Empfehlung 5: „barrierefreies bad umbau" (9 Imp, Pos 76) + Position-41-Variante
„badezimmer barrierefrei umbauen": Umbau-Intent stärken mit exaktem Anchor-Text aus Checklisten-/Förderseiten.
Empfehlung 1 (treppenlift-kosten Rechner) und 3+4 (hausnotruf Tabellen) hatte die Parallelsitzung am selben
Tag bereits umgesetzt (Commits 714ea0f, e79c537).

## SERP-Check (live, 01.12.2026, über Web-Suche dokumentiert)
„wie plane ich ein barrierefreies badezimmer": OBI, ADAC, mobil-bleiben.de, geberit.de, pflege.net,
BAUHAUS — alle strukturieren Planung über DIN-18040-2-Maße, produkt- und ausstattungslastig.
Unser Mehrwert: ehrliche Quellenkette mit Abrufdatum, Norm-Funktions-Einordnung (Planungshilfe statt
Rechtsstandard), Pflegekassen-Kontext ohne Bewilligungszusage, keine Produktempfehlung.

## Quellen (alle am 01.12.2026 geladen und verbatim verifiziert; Evidence in research/evidence/bad-umbau-gsc-011226/)
- [6] DIN Verbraucherrat (din.de): „Im Februar 2023 werden die Entwürfe der Normenreihe DIN 18040 …
  Teil 2 „Wohnungen" veröffentlicht. Die Einspruchsfrist endet am 06. März 2023." → Norm-Entwurf-Status belegt.
- [7] mobil-bleiben.de: „Laut DIN 18040-2 braucht ein barrierefreies Bad vor WC, Waschbecken, Wanne und im
  Duschplatz je 120 × 120 cm Bewegungsfläche, rollstuhlgerecht 150 × 150 cm. … lichte Durchgangsbreite der
  Badezimmertür beträgt mindestens 80 cm, rollstuhlgerecht 90 cm. … Bei privaten Umbauten ist die DIN meist
  Planungshilfe; ab Pflegegrad 1 … bis zu 4.180 Euro je Maßnahme auch ohne Normmaße möglich."
- [8] nullbarriere.de (Impressum: HyperJoint GmbH): „≥120 cm", „150 cm x 150 cm (Wenden)",
  „Bewegungsflächen dürfen sich überlagern."
- [9] SeniorBad GmbH (Laußnitz, Anbieter-Planungstabelle): 120×120/150×150, Absenkung höchstens 2 cm,
  Tür mind. 80/90 cm, Haltegriff-Oberkante 85 cm, Klappsitz-Sitzhöhe 46-48 cm.
- 4,5/8 m²-Faustwerte aus der GSC-Empfehlung: NICHT veröffentlicht — auf keiner zugänglichen Quelle
  verifiziert (pflege.net liefert 403 WAF auf curl, BAUHAUS/SeniorBad/mobil-bleiben/nullbarriere führen die
  Werte nicht). Keine unverifizierten Zahlen.

## Bewusste Entscheidung
Keine Ausgaben-Angabe „gültige Ausgabe 2011-09" im Artikel: das Datum war nur im din.de-Such-Snippet
sichtbar, nicht auf einer geladenen Seite. Stattdessen Entwurfs-Status über [6] formuliert.
Kannibalisierungs-Check: kein neuer Kosten-Abschnitt — badumbau-kosten besitzt Kosten-Intent; stattdessen
Inline-Verlinkung und Ablauf-/Angebots-Verweis.

## Änderungen
- bad-umbau-barrierefrei.json: description (+„Maße nach DIN 18040-2", 147 Zeichen ≤ 160), Intro als Array
  mit direkter Zahlenantwort (Absatz 2), neue Sektion 2 „Wie plane ich ein barrierefreies Badezimmer?"
  (exakte GSC-Frageform) mit Maß-Tabelle (4 Zeilen) + note + paragraphs_after, Abschnitt 3 ersetzt die
  „nennt keine Mindestmaße"-Lücke durch Verweis auf die neue Sektion mit ehrlicher Originalnorm-Grenze,
  neue FAQ mit derselben Frageform, Quellen 6-9.
- article-renderer.mjs: INLINE_LINK_HREFS += /bad-umbau-barrierefrei.html, /badumbau-kosten.html
- tuerbreiten-schwellen-schnellcheck.json + wohnumfeldverbesserung-beantragen.json: je ein Inline-Anchor
  mit exakt „barrierefreies Bad umbauen" auf die Zielseite (Empfehlung 5).
- Im Artikel: Inline-Link [Badumbau-Kosten](/badumbau-kosten.html) in paragraphs_after.

## Gates (alle lokal grün)
- npm test: exit 0 (build, build:launch, test_site 45 Seiten, test_articles, test_cross_links,
  test_titles_meta, measurement, consent Playwright 20 passed, test_partner ALL PASS).
- validate_edits_011226.py: alle Zitationen ≤ 9 Quellen auflösbar, Inline-Targets whitelisted, JSON parse OK.
- Scorer (research/geo_citability_scorer.py): live vorher 51.2 (identisch zum Baseline-Dokument),
  lokal nachher 51.4, 13 Blöcke (vorher 12), Noten 9C/3D/1F (vorher 8C/2D/2F), 7 Blöcke optimaler Länge.
  Keine Regression; +10-Gate gilt für Rewrites, dieser Lauf war Query-Kalibrierung.
- Mobil 390 px: overflowX 0 auf allen drei geänderten Seiten; Sektion sichtkontrolliert (mobile + desktop
  Screenshots in ~/.hermes/profiles/milo/cache/scratch/badumbau_gsc_*). Desktop: alle 3 Tabellenspalten
  sichtbar; mobil horizontal scrollbar im .table-scroll (Seitenstandard), tbl-cap sichtbar.
- Inline-Anchor im dist verifiziert: „barrierefreies Bad umbauen</a>" je 1× auf tuerbreiten- und
  wohnumfeld-Seite (Absolute-URLs, LAUNCH-Build).

## Deploy
SHA/CI-Run/Live-Readback: im Abschlussbericht dieses Laufs (Cron-Report) dokumentiert.
IndexNow-Neuübermittlung für die drei geänderten URLs nach Deploy.
