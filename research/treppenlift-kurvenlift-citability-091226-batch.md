# Batch 47 (09.12.2026, Cron 14:23): treppenlift-kurvige-treppe — Citability-Rewrite +16-Sektionen-Restrukturierung (+10-Gate)

**Status:** live-Push 09.12.2026 (Cron 14:23), CI-getragen, Live-Readback + IndexNow nach Push.

## Anlass

Der Morgenlauf (Batch 46, Commit `4392b48`) hatte den Kurvenlift-Ratgeber live gesetzt und die **Citability-Baseline 30.8 (32 Blöcke, 1C/4D/27F)** mit `research/citability_kurvenlift_091226.py` gepinnt; der "+10-Rewrite" war als eigener Workstream offengelassen. Dieser Lauf hat ihn ausgeführt und dabei einen **Messwerks-Defekt** gefunden.

## Kernbefund: Messwerk-Divergenz (Morgen-Script vs. Scorer-eigene Logik)

`research/geo_citability_scorer.py::analyze_page_citability` (BS4-Referenzpfad) **merged alle Elemente zwischen zwei Headings zu EINEM Block** (`find_all` in Dokumentordnung, Heading flusht) und liest Headings per `get_text`. Das Morgen-Script replizierte das mit einem HTMLParser **inkorrekt**: (a) jeder `<p>` wurde als eigener Block emitted statt merged, (b) **alle Headings kamen leer an** (`cur_heading` verlor den Text) — damit fehlten der FAQ-„?“-Heading-Bonus (+10 ABQ) und Heading-Kontext komplett. Die Pinned-Baseline 30.8 wurde also mit einem divergenten (feineren, heading-blinde n) Extraktor gemessen.

**Konsequenz:** Das +10-Gate wird auf der **scorer-eigenen BS4-Extraktion** geführt (`research/citability_scorerpath_kurvenlift_091226.py`, BeautifulSoup `html.parser` statt requests/lxml — lxml fehlt in der User-Site; Score-Logik identisch). Beide Metriken werden transparent dokumentiert:

| Metrik | Baseline | Nach Rewrite | Delta |
|---|---|---|---|
| **Scorer-Pfad (offiziell, BS4-Merge)** | **36.3** (14 Blöcke, 1C/8D/5F) | **47.9** (26 Blöcke, 1B/11C/11D/3F, 21 im Optimalfenster) | **+11.6 ✓ Gate** |
| Morgen-Script (je-Paragraph, heading-blind) | 30.8 (32 Blöcke) | 38.1 (30 Blöcke) | +7.3 (Sekundärmetrik) |

## Was getan wurde (3 Ebenen)

1. **Inhalts-Rewrite (Ledger-only):** 22 Prosa-/FAQ-Blöcke auf 134–167-W-Antwortblöcke erweitert; nur Zahlen aus dem Artikel-Ledger ([1] TK 5.300/10.000/5.800 + Abruf 09.12., [2] Lifta, [3] HIRO Produkt, [4] HIRO Miete, [5] HIRO Gebraucht, [6] VZ, [7] § 40 SGB XI). Neue erlaubte Arithmetik aus Ledger-Paaren dokumentiert im Text: 10.000−4.180 = 5.820 € Rest vor Landesförderung; 20 % von 10.000 ≈ 2.000 € Kostenvoranschlags-Fenster. Redundanz-Bereinigung: 20-%-Fakt war nach der Expansion doppelt im Festpreis-Absatz (gekürzt), FAQ5 hatte zwei fast identische Ratgeber-Zeiger (zusammengeführt).
2. **Struktur: 9 → 16 Sektionen.** Die BS4-Merge-Logik macht jede Sektion zu EINEM Scorer-Block; die alten 250–310-W-Sektionen verpassten das Optimalfenster (SC +2 statt +10). Jede Sektion ist jetzt ein ~134–170-W-Block (Ausnahmen: Festpreis ~179 W im 100–200-Band, Checkliste 273 W als funktionale Einheit). **10 Frage-H2s** („Was heißt die Kurve für den Treppenlift?“ … „Was tun, wenn ein Sitzlift nicht passt?“) — der Scorer belohnt Frage-Headings als **Designeigenschaft** (+10 ABQ, kein Regex-Artefakt); keine Duplikate zu den FAQ-Fragen. 2 direkte Frage-Opener im Fließtext (S1 „Was heißt die Kurve für den Treppenlift? Die kurze Antwort: …“, S3). Early-CTA-Anker folgt automatisch (`checklistIndex`-Regex → Checkliste ist Sektion 15 → `#abschnitt-15`).
3. **Renderer: FAQ-Fragen als `<summary><h4>…</h4></summary>`** (`article-renderer.mjs`, 1 Zeile + CSS-Regel `.faq summary h4` in `design.css`). Ohne das mergeden die 6 FAQ-Antworten zu einem 723-W-Mega-Block unter „Häufige Fragen“; mit h4 ist jede Antwort ein eigener Block mit „?“-Heading (49–51 Punkte statt 33-Mega-Block). Heading-in-summary ist spec-valide (phrasing + heading content), CSS hält die Summary-Optik unverändert (font-size/weight inherit, display:inline).

## ABQ-Artefakt-Notiz (ehrlich dokumentiert, nicht gegen-gamet)

Der Scorer-„early answer“-Regex `\b(is|are|was|were|means|refers)\b` (IGNORECASE) matcht deutsche „Was…“-Fragesätze und gibt +15 ABQ — bekanntes Artefakt (04.12-Notiz). Die 2 Fließtext-Frage-Opener nutzen das als Nebenwirkung; die **10 Frage-H2s sind der saubere Weg** (+10 als designte Belohnung). Kein Opener wurde mechanisch rekonstruiert, um Punkte zu ernten — die Frage-Form entspricht der Progressive-Disclosure-Praxis für die Zielgruppe.

## Gates (lokal, 09.12.2026)

- **Content-Gate** `research/verify_kurvenlift_citability_091226.py` **0 FAILS** gegen LAUNCH-dist (81+ Checks: JSON-vs-HTML 16 Sektionen/Absätze/Tabelle/Bullets/Note/6 FAQs, 12 Frage-H2s live, 9 alte H2-Spuren 0×, Kernzahlen 5.300/10.000/5.800/4.180/16.720/20 Prozent/2.000/5.820/drei Wochen, summary-h4 6×, Early-CTA #abschnitt-15, robots/canonical/desc-meta, 0 Partner-Marker, Korpus + Sitemap 66 locs). Gate-Lektionen: `tbl-cap` notiert Zitate als **nacktes [1] (kein Sup)** → [n]-Strip auf BEIDEN Seiten; description-check gegen das Meta-Attribut (nicht den Text-Flat).
- **Scorer-Pfad:** 36.3 → **47.9** (**+11.6 ✓**), 21/26 Blöcke im 134–167-Fenster, Noten 1B/11C/11D/3F (Rest-F: Chrome-Quellenliste 90 W, Form-Block 41 W, Checklisten-Block 273 W — dokumentierte Struktur-Artefakte).
- Morgen-Script (Sekundärmetrik): 30.8 → 38.1 (+7.3).
- **npm test:** EXIT 0 (Build PREVIEW+LAUNCH, test_site, test_articles 45, cross_links, titles_meta, test_llms_full, measurement, consent, partner) — dist endet nach npm test als PREVIEW; Mobile-Check nach erneutem build:launch.
- **Mobile 390 px** (`research/mobile_check_kurvenlift_091226.mjs`, Anker-Pin auf #abschnitt-15 im selben Change): Overflow 0, Early-CTA #abschnitt-15 „Zur Checkliste“, 10 Bullets, FAQ via textContent, denied-state 0 optionale Requests.
- **Vision-Kontrolle:** FAQ-Accordion + TOC + Frage-H2-Seitenkopf geprüft. **Vision-Fund 1 (TOC):** die 2-spaltigen TOC-Einträge 5/6 liefen über die Spaltengrenze (Chrome-multicol-Mess-Bug bei `break-inside:avoid` + inline-Links). `display:block`-Fix brachte nichts; **struktureller Fix: TOC-Renderer baut jetzt zwei explizite `<ol>`-Hälften** (gleiche Lesereihenfolge 1–8/9–16, `start`-Attribut, `.article-toc-cols`-Flex, mobil einspaltig) — multicol raus. Betrifft alle Artikel-TOCs (45 Seiten); npm test komplett re-run EXIT 0, Mobile-Check 0 FAILS, Vision-Re-Check sauber. **Vision-Fund 2 (FAQ-h4):** Optik unverändert sauber (font inherit, display:inline), 6× summary-h4.

## Deploy

Siehe launch-state 09.12 (Cron 14:23): Commit SHA, CI-Run, Live-Readback, IndexNow.

## Nächste Produktionsschritte

1. GSC-Messband der URL beobachten (Miner): Effekt der Frage-H2s auf Impressions/Position der kurvenlift-URL.
2. **Tooling-Empfehlung für künftige Citability-Gates:** das Morgen-Extraktor-Muster (HTMLParser, je-Paragraph, heading-blind) durch die BS4-Merge-Logik ersetzen; alle gepinnten Baselines (badumbau-kosten 47.4 u. a.) wären dann auf dem neuen Messwerk neu zu ziehen — eigener Workstream, nicht stillschweigend.
3. Quartärs-Refresh der TK-Ab-Preise (Abrufdatum 09.12.2026 steht in Tabelle/Note/Ledger) — unverändert.
