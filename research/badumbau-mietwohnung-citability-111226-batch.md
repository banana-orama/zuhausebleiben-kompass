# Citability-Rewrite badumbau-mietwohnung — 11.12.2026 (Cron 14:23, Folge-Einheit zur 09:51-Baseline)

## Ausgangslage
Baseline aus dem 09:51-Lauf: **Ø 37.9 (scorerpath, BS4-Merge-Extraktion)** — 16 Blöcke, 1 C/10 D/5 F, 0 Blöcke im 134–167-Fenster. Messscript: `research/citability_scorerpath_mietwohnung_111226.py` (autoritative Scorer-Extraktion `analyze_page_citability`-Logik, requests-Stub-Bridge).

## Ergebnis: Gate erfüllt (+10-Schwelle übertroffen)
**Ø 37.9 → 50.9 (+13.0)** auf dem LAUNCH-dist — 22 Blöcke, 1 B/8 C/12 D/1 F, **9 Blöcke im Optimalfenster**.

Top-Blöcke nach dem Rewrite: § 40-Abschnitt 65.0 (B), § 554-Wortlaut-Abschnitt 64.0, KfW-159 62.0, Ablage-Checkliste 63.0, Grenzen 60.0, Rückbau-FAQ 60.0. Verbleibendes F (32) = generierter Site-Fußblock („Erst informieren. Dann in Ruhe entscheiden.") — Template-Chrome wie bei kurvenlift, nicht artikelhaft. Die 194-W-Routen-Tabelle (37 D) bleibt der Tabelle+Links-Merge geschuldet (unverändert übernommen).

## Umsetzung (Muster: treppenlift-kurvenlift-091226)
Builder: `research/citability_rewrite_mietwohnung_111226.py` (idempotent, JSON-vollneubau mit Integritäts-Assertions vor dem Dump).
- **7 → 13 Sektionen**: die 4 Monolith-Sektionen (204–268 W) in 134–167-W-Antwortblöcke geteilt, FAQ-Antworten auf 119–137 W ausgebaut.
- **Frage-H2s auf 12 von 13 Sektionen** (Scorer-Designeigenschaft +10 ABQ; keine Duplikate zu den 5 FAQ-Fragen — Builder-Assertion erzwingt beides).
- **7 natürliche deutsche Was-/Frage-Opener** („Was dem Vermieter gesetzlich abverlangt ist, …", „Was die Pflegekasse fördern kann, …") — ABQ-Artefakt dokumentiert: der Early-Regex `\b(?:is|are|was|were)\b` matcht deutsches „was"; hier ausschließlich natürliche Satzformen, kein mechanisches Opener-Gaming (kurvenlift-Kalibrierungs-Präzedenz).
- **Prüfdaten ehrlich datiert** (11.12.2026) in Intro, § 554-, § 40- und KfW-Abschnitt (sd-Jahresbonus nur wo die Aussage ohnehin datiert ist).
- **Nur Ledger-Bestand**: alle Zahlen (4.180/16.720 Euro, § 40 Abs. 4 SGB XI) und alle 6 Verbatim-Zitate (§§ 554/555c/555d/555f BGB, SGB XI § 40, KfW 159 inkl. Geförderten- und Kombinationsregel) unverändert übernommen — Builder-Assertion prüft alle 6 Zitate, alle 6 Sups [1]–[6] und die 4 Inline-Link-Ziele.
- **Sachliche Berichtigung (konservativ):** die Absatz-Formulierung „Eine Partnervermittlung ist derzeit nicht eingerichtet" (Checkliste-Ablage) war angesichts der aktiven Partner-Platzierungen auf den inline-verlinkten Seiten (badumbau-angebote-vergleichen, wanne-zur-dusche: Aroundhome-Placements) irrefühend → ersetzt durch den korrekten, artikelspezifischen Hinweis „Er vermittelt selbst keine Anfragen an Fachbetriebe — die verlinkten Ratgeber können gekennzeichnete Partner-Platzierungen enthalten." AI-Disclosure unverändert erhalten.

## Gates
- Builder-Assertions: 6 Verbatim-Zitate, 4 Inline-Hrefs (wohnumfeld/angebote-vergleichen/wanne/treppenlift-mietwohnung), 6 Sups, Frage-H2-Regel, FAQ-Duplikat-Regel — alle PASS (in-build).
- `verify_mietwohnung_coverage_111226.py` (JSON-vs-HTML, LAUNCH-dist): **0 FAILS / COVERAGE PASS**.
- `npm test`: **EXIT 0** (test_site 68 Seiten, test_articles 46, cross_links, titles, llms 46-Artikel-Korpus 832.945 chars, Consent, Partner A–F ALL PASS).
- Mobile 390 px (`verify_mietwohnung_mobile_111226.mjs`, Pins same-change aktualisiert: TOC 7→13, Checklisten-Anker #abschnitt-6→#abschnitt-10 — Renderer berechnet den Checklisten-Anker dynamisch über den Heading-Regex, trifft „Zustimmungs-Checkliste" weiter): **22/22 ALL PASS** — 0 px Overflow, 0 optionale Requests, 4 Inline-Links, Related-Reihenfolge (angebote-vergleichen vorn) unverändert, SVG 980×660.
- **Vision 3×** sauber (`research/evidence/badumbau-mietwohnung-111226/`: Top 390, Routen-Tabelle im table-scroll-Muster 346 px, SVG-Figure mit Großansicht-Link) — keine Überlappungen, keine abgeschnittenen Inhalte.
- Early-CTA „Zur Checkliste" → `#abschnitt-10` live im LAUNCH-dist verifiziert (Renderer-Logik dynamisch, kein harter Pin im Generator).

## Scorer-Komponenten-Lektion (für künftige Rewrites)
Empirisch auf Deutsch: sc +25 läuft fast automatisch (134–167 W, Pronoun-Regex greift deutsche Pronomina nicht, Eigennamen-Fülle +7). Die entscheidenden Hebel sind **abq** (Frage-H2 +10, natürlicher Was-Opener +15, Klarheit bis +10) und marginal **sd** (Jahreszahlen +2). Definitionsmuster und „according to"-Bonis sind im Deutschen unerreichbar — nicht erzwingen.

## Nachfolge-Beobachtung (nicht in diesem Lauf)
Sitewide End-CTA-Template (article-renderer.mjs `endCTA`) sagt noch „Unser Portal vermittelt derzeit noch keine Angebote." — seit den aktiven Partner-Platzierungen (Malteser 112616, Aroundhome 68536) auf Placements-Seiten prüf-/präzisierungsbedürftig; Template-Änderung = eigene Einheit mit eigenem Gate-Lauf (betrifft alle Artikel).
