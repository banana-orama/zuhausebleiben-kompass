# Batch-Protokoll: 50. Ratgeber wc-hoeher-setzen (28.12.2026)

## Auslöser (SERP-geführt, Wartemodus-Kluster-Erweiterung)
- GSC-Fenster 28.12 lieferte keine editierbare Calibration-Einheit (alle Empfehlungen durch die 1-Imp-Regel gesperrt, Page-2-Chancen 0, Wartungs-Band-Frage bereits im Artikel abgedeckt, PG2-Restzahl geparkt). Nach Betreiber-Direktive (Traffic-Phase: SERP-geführte Cluster-Erweiterung als Token-Spende) neues Long-Tail-Briefing im Bad-Cluster.
- SERP-Check 28.12 (web_search, 2 Anfragen): Intent „WC höher setzen / barrierefreies WC" wird von 6+ frisch gepflegten Quellen bedient (pflegeheimat24 29.09.2026, konstruktionsfuhrer 25.07.2026, pflegekompass 28.11.2026, mobil-bleiben, pflege.de, toom). Kern-Split im SERP-Konsens: bauliche WC-Erhöhung → Pflegekasse § 40 SGB XI (bis 4.180 €), Toilettensitzerhöhung → Krankenkasse § 33 SGB V (Hilfsmittelverzeichnis PG 33) — die Zuständigkeits-Verwirrung ist das SERP-Schwachfeld.
- **Verbesserung gegenüber der Konkurrenz:** (1) beide Zuzahlungs-Wege aus dem Gesetzestext (§ 40 Abs. 3: 10 %/max. 25 € Pflegehilfsmittel vs. § 33 Abs. 8 → § 61 Satz 1: 10 %/min. 5/max. 10 €) statt Portal-Echos; (2) der Höhen-Widerspruch dokumentiert statt geglättet (mobil-bleiben: 46–48 nur rollstuhlgerecht vs. toom: barrierefrei ODER rollstuhlgerecht); (3) Kostenspannen-Widerspruch höhenverstellbar (800–1.300 vs. 2.500–6.000 €) im Wortlaut mit Attribution; (4) keine KfW-Claims → Datei bleibt außerhalb des 455-B-Sweeps; (5) §61-Flip-Abhängigkeit offen dokumentiert (Ready-to-Fire-§61-Klasse +1).

## Quellen (9, alle live verbatim am 28.12.2026 geprüft)
Ledger `research/wc-281226-ledger.json`, **38/38 Zitate verbatim** (Gate `research/verify_wc_quotes_281226.py`). Evidenz-HTMLs in `research/evidence/wc-281226/`.
- Gesetze: § 40 SGB XI (4 180/16 720, Abs. 7 3/5-Wochen-Fiktion), § 33 SGB V (Abs. 1 Verzeichnis-Prinzip, Abs. 8 → § 61), § 61 SGB V (Satz 1: 10 %, min. 5, max. 10 €) — gii-Konsolidierter Stand 28.12.
- Portale: pflegeheimat24 (Stand 29.09.2026, PG-33-Listing-Satz, DIN-Zahlen, Kostentabelle), mobil-bleiben (DIN-Unterscheidung, Händlerbeispiele), konstruktionsfuhrer (§ 40/§ 33-Irrtum-Klärung, Stand 25.07.2026), pflegeanteil (Du-Form, nur wörtlich), toom (Kosten-Tabelle, „grobe Orientierungswerte"), BARMER (Kassen-Zuzahlungsbestätigung).
- **REHADAT-GKV-Beleg fehlt:** 3 Versuche (2 Pfade) lieferten 503 — Verzeichnis-Listing doppelt Portal-attribuiert (pflegeheimat24 + konstruktionsfuhrer), im Ledger ehrlich dokumentiert, nicht am Verzeichnis selbst belegt.
- **recht.bund.de/bgbl/1/2026/228 curl 403 (Bot-Wall)** → die 01.01.2027-Zuzahlungsänderung (7,50/15 €) steht BEWUSST NICHT im Artikel; Datei in `operations/ready-to-fire-010127.md` Abschnitt 3 (§61-Klasse) nachgetragen, Flip am 01.01 mit BGBl-Readback.

## Article-Struktur
Intro mit Zahlen-Direktantwort, 9 Sektionen (Kurz-beantwortet-Attributionstabelle, Weg-Entscheidung, Höhen mit Quellen-Widerspruch, Sitzerhöhung/Rezept/Zuzahlung, bauliche Routen, Pflege-/Krankenkasse-Tabelle, Mietwohnung, Checkliste vor dem Auftrag, Grenzen), 6 FAQs, 2 Tabellen mit Notes, 1 SVG-Redaktionsgrafik (KI-Illustration gekennzeichnet). Title 34 + Suffix 26. Sie-Ansprache; Du-Form nur innerhalb wörtlicher Zitate (pflegeanteil/toom).

## Gates (alle lokal auf diesem Stand)
- **Quotes-Gate:** 38/38 PASS.
- **Content-Support-Gate:** `verify_wc_content_281226.py` ALL PASS (67-String JSON-vs-HTML-Coverage inkl. Tabellen/Notes/Bullets — mit dem tbl-cap-[n]-Strip auf beiden Seiten, 6 FAQ je Q+A, Anker 1–9, TOC-Hälften start="6", 9 Quellen + Sups 1–9, SVG-Asset + XML, Early-CTA badumbau-angebote-vergleichen, cross-links Front-Position auf bad-umbau-barrierefrei, llms-Eintrag, llms-full 6 Dauer-Asserts, RSS 50 Items, Sitemap 72 locs, JSON-LD, 10 Absenzen inkl. „7,50" und „4.000 €/WE", 12 Kernzahlen-Wortlaute).
- **SVG-Geometrie + Mobile:** `verify_wc_svg_mobile_281226.mjs` PASS (31 Items, 0 out-of-viewBox, 0 Overlaps; Mobile 390: 0 px Overflow, imgH 227 px mit lokal gerouteten Assets, FAQ per textContent, Tabellen-Scroll, Checklisten-H2, TOC 2 Hälften, Related 3 bad-Ziele, CTA-Kette checklist_top→abschnitt-8 + compare_top→badumbau-angebote + editorial_contact mailto). **Vision-Iteration 2:** Erstlauf fand Fußnote×Inset-Kollision und Marker-4 auf der Schüssel — SVG umstrukturiert (Inset in Legenden-Spalte, Marker auf den Griff), Zweitlauf sauber.
- **npm test:** EXIT 0 (50 Artikel, Partner A–F ALL PASS, llms-Dauer-Gate, Consent, cross_links, titles).
- **Citability-Baseline (BS4-Merge, scorerpath):** Ø **38.4** über 19 Blöcke (15 D / 4 F, 3 Blöcke im 134–167-W-Fenster) — Baseline für spätere Calibrierung, kein Gate.

## Verdrahtung (same-commit)
- `article-renderer.mjs`: isBad + `s.startsWith('wc')` (Slug-Klassifizierung bad), specialMap +1 (wc → badumbau-angebote-vergleichen, „Angebote für den WC-Umbau vergleichen"), INLINE_LINK_HREFS +2 (/hilfsmittel-dusch-wc-uebernahme, /badumbau-mietwohnung).
- `test_cross_links.py`: is_bad + wc (beide Regex-Stellen im selben Commit, per Skill-Pitfall).
- `test_articles.py`: 49 → 50.
- `research/llms-txt.py`: SUMMARIES +1, SECTION_MAP Bad +1 (50 Artikel).
- `data/cross-links.json`: bad-umbau-barrierefrei Front-Slot wc-hoeher-setzen (stärkste Imp-Seite des Clusters als Host) + rationale.
- `operations/ready-to-fire-010127.md`: §61-Zuzahlungs-Klasse +1 Datei (wc-hoeher-setzen) mit Flip-Anweisung.

## Grenzen
Alle Kostenangaben sind Portal-/Anbieterangaben mit Abrufdatum, keine Marktmittelwerte; Höhen/Flächen sind Portal-Darstellungen der DIN 18040-2, keine Norm-Wiedergabe (Normtext kostenpflichtig); keine Rechts-/Steuer-/Medizin-Beratung; Zuschuss = Ermessen, keine Bewilligungszusage; Verzeichnis-Listing nicht am REHADAT-Original belegt (503 ×3); §61-Beträge gelten Stand 28.12.2026, Änderung ab 01.01.2027 im Ready-to-Fire-Flip.

## Nachtrag 28.12 (Adoption des Parallel-Commits)
Der parallele 455-B-Lauf (12:51:54) hat den frisch gestagtenen WC-Stand komplett in **seinen** Commit `7bcf2ff` geschluckt — alle 14 WC-Dateien sind dort byte-identisch zum finalen Stand (`git diff --quiet` gegen Arbeitstand: leer), die Commit-Message erwähnt sie nicht. Behandlung nach Stranded-Commit-Protokoll: fremde Message nicht blind vertraut, stattdessen **eigene Acceptance auf HEAD** — build:launch + test_articles (50) + test_cross_links + test_titles_meta + test_llms_full (210 PASS, 912.794 chars) + test_site (78 Seiten, 72 locs, LAUNCH) + quotes 38/38 + Content-Gate ALL PASS. Kein erneuter Content-Commit nötig; dieser Nachtrag dokumentiert nur die Übernahme. GSC-/Ops-Sessions im geteilten Workdir bitte `git add`-Staging respektieren oder vor eigenem `git commit` per Pfad-Spec committen (`git commit -- <paths>`), damit fremdes Staging nicht mitgeschluckt wird.

## Offene Folge-Einheiten
1. Nach Push: CI-Wait + Live-Readback (Artikel 200, robots, Needles, Front-Slot auf bad-umbau, Sitemap 72) + IndexNow ×2 (Artikel + Homepage).
2. 01.01.2027: §61-Flip für wc-hoeher-setzen über die Ready-to-Fire-§61-Klasse (BGBl 228/VO-Readback, dann 7,50/15).
3. REHADAT-Beleg nachholen, sobald rehadat-gkv.de wieder antwortet (Quelle [10] + Gate-Erweiterung).
4. GSC-Messband: qp-Zeile „wc höher setzen"-Familie auf /wc-hoeher-setzen.html (1-Imp-Regel führt das Band).
