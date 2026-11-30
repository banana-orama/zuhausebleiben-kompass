# Briefing 11: Wohnberatung-Anlaufstellen (30.11.2026, Cron 09:23)

## Entscheidung
- **Neuer Artikel:** `content-ready/wohnberatung-anlaufstellen.json` — 42. Ratgeber. Journey-Einstieg („wer berät mich kostenlos und unabhängig?“) vor allen Antrags-/Kaufmomenten; trägt Leser zur Wohnumfeld-Antragsstrecke (specialMap-CTA) und ins Care-Cluster.
- **SERP 30.11.:** ~6–8 dedizierte Ratgeber (junior-senior 11/26, pflege-helfer24 11/26, rentnerrabatt 08/26, ifba 04/26, barrierefreie-immobilie, pflegekasse-badumbau, meinpflegeplan) — überwiegend Leadgen-/Affiliate-Magazine mit Interessenkonflikt; ifba ist selbst kommerzielles Institut. Kein Portal dokumentiert die Stellen-Landschaft mit verbatim-belegten Kosten-/Neutralitäts-Angaben. Density unter den Verwerfungs-Referenzen (Entlastungsbetrag 10+, Haltegriffe 8+). **Verwerfen-Liste unberührt** („Wohnberatung“ kam in keinem Verwerfungs-Eintrag vor).
- **Gegenkandidat „Homelift/Hauslift“ verworfen (dieser Lauf):** vendor-dominierte SERP (LIFTON, Lifta-Homelift-Ads), keine institutionelle Beleglage — technische Behauptungen wären reine Hersteller-Echos. Aufbegehrt für später, wenn ein Partnerzugang existiert.
- **Kannibalisierung:** abgegrenzt gegen wohnumfeldverbesserung-beantragen (Antragsstrecke, Besitzt 4.180-Strecke — hier bewusst 0× Beträge), pflegegrad-antrag (Antrag-Maschinerie), region pages (PSP-Kontaktlisten je Land, 7 indexierbar — Artikel liefert bundesweite Orientierung + Fundstellen, kein Adressverzeichnis).
- **Zero-Click-Challenge:** Der Mehrwert gegenüber einer AI-Antwort = verbatim-belegte Stellen-Tabelle (wer, kostenlos, Rechtsbasis), Neutralitäts-Kriterium (KBV-„anbieterneutral“ als messbares Qualitätsmerkmal), Vorbereitungs-Checkliste für den Termin — keine reine Aufzählung.

## Quellen (7, alle live 30.11.2026, Evidenz research/evidence/wohnberatung-301126/)
1. § 7a SGB XI Pflegeberatung (gii, ISO-8859-1-Pipeline) — Beratungsanspruch, Versorgungsplan, häusliche Umgebung
2. § 7b SGB XI (gii) — Beratungsangebot/Beratungsgutschein, 2-Wochen-Frist nach Antragseingang
3. § 7c SGB XI (gii) — PSP (Landesvorbehalt! + Aufgaben „umfassende sowie unabhängige Auskunft und Beratung“)
4. Bundesfachstelle Barrierefreiheit /Wohnberatung — Definition + Themen + „unterschiedliche Institutionen“ + 16-Länder-Listung (BAG Wohnraumanpassung) + Verein Barrierefrei Leben Online-Wohnberatung
5. verbraucherzentrale.de 43190 — „kostenlos und freiwillig“, Stellen-Liste (PSP, kommunale, kirchliche/Wohlfahrtsverbände), Angehörigen-Anspruch, Hausbesuch, Frühzeitig-Tipp
6. wohnberatung-nrw.de (KBV Volmarstein, Träger: Evangelische Stiftung Volmarstein) — als **gekennzeichnetes regionales Beispiel** mit ehrlicher Reichweiten-Grenze (nur nördlicher EN-Kreis) + „unabhängig vom Einkommen, Pflegegrad und Schwerbehinderung immer kostenlos und anbieterneutral“
7. digitale-wohnberatung.bayern — „gefördert durch das Bayerische Ministerium für Familie, Arbeit und Soziales“, PLZ-Suche

**Nicht verwertet (dokumentiert):** gesund.bund.de PSP-URLs (alle Varianten = SPA-Shell/Redirect zur Startseite, auch Browser-Render 0× „Stützpunkt“ — Seite existiert nicht), bundesgesundheitsministerium.de/pflegestuetzpunkt.html 404, BAG nur via Wayback-Snapshot 23.05.2024 der ALTEN Domain (wohnungsanpassung-bag.de) — BFB liefert den Listing-Satz live, Wayback-Snapshot verworfen. Caritas-Timout ×2, Diakonie-Pfad 404 (Wohlfahrtsverbände über VZ-Liste belegt). **Rechts-Feinschliff vor Build:** FAQ „Das Gesetz sichert Pflegeberatern die Vergütung über die Pflegekassen“ gestrichen — § 7a Abs. 5 betrifft nur private Versicherer (Verbatim-Disziplin, vor der Quote-Verifikation korrigiert).

## Verifikation
- **Quote-Gate 24/24** (`research/verify_wohnberatung_quotes_301126.py`): 20 Verbatim-Quotes je Quellendatei zugeordnet + 23 JSON-Zitate gegen Quellen-Gesamttext + Zitier-Integrität ([1..7], checked_at 30.11.) + Hygiene (0× Em-Dash, 0× U+00AD, 0× 4.180, 0× awin/sponsored) + Title 63≤65 / Desc 154≤160.
- **Content-Gate ALL PASS** (`research/verify_wohnberatung_content_301126.py`, LAUNCH-dist): robots index,follow, kein noindex, Canonical, Title==JSON+Suffix, **JSON-vs-HTML-Vollständigkeit 0 fehlend** (h1/intro/sections/bullets/tabelle(th+cells+note)/paragraphs_after/faq/sources+Daten/SVG-alt+caption), 54 Zitat-Sups, source-Anker 1–7, Related via `<section class="related">` = 3 care-intern (wohnumfeld, hilfsmittel, tuerbreiten), Early-CTA checklist_top→#abschnitt-6 + compare_top→wohnumfeld (specialMap), Inline-Link gerendert, SVG 1100×780 + KI-Kennzeichnung, JSON-LD Article+Breadcrumb+FAQPage, 4 Absenzen 0×.
  - **Gate-Fallen (wieder bestätigt):** Sup-Strip hinterlässt Leerzeichen vor Satzzeichen → Punct-Cleanup nötig; href steht VOR data-cta-id im Anchor → Attribut-agnostisch parsen; Inline-Link-Markdown muss vom Needle-Seite-Strip gedeckt sein.
- **SVG-Gates:** getBBox-vs-viewBox 0 Overflow, Pairwise Text/BOX 0 Overlaps (`research/svg_check_wohnberatung_301126.mjs`) + **Vision 2 Runden** (Runde 1: Legende semantisch falsch — Marker 2–4 je Spalte doppelt (Frage+Ergebnis), 5 = Hinweis; Legende korrigiert auf 3 konsistente Zeilen; Runde 2 sauber, Screenshot evidence/svg-vollansicht.png).
- **Mobile 390 px 0 px Overflow** (`research/verify_wohnberatung_mobile_301126.py`): Tabelle 346 px Scroll-Container, 6 FAQs, 7 Quellen, CTAs korrekt, imgH 246 px (korrekte Aspect-Ratio). **Neue Lektion: NEUER Artikel + LAUNCH-Build = absolute Asset-URL 404 auf Produktion bis zum Deploy → Alt-Box mit 569 px Fake-Höhe.** Mobile-Check routet Produktions-Asset-URLs auf lokale dist (route.fulfill); SVG bekommt width/height-Attribute (intrinsische Größe).
- **npm test EXIT 0** auf vollem Baum (42 Artikel je test_articles, cross_links 42/18, titles/measurement/consent/partner), verify_checklists_build ALL PASS (**RSS 42**, JSON-LD Checklisten 8, llms).

## Renderer/Config (Same-Commit)
- `article-renderer.mjs`: isCare-Regex +`wohnberatung` (BOTH-Stellen-Regel: auch test_cross_links.py), specialMap +1 (→ wohnumfeldverbesserung „Wohnumfeld-Zuschuss beantragen“), INLINE_LINK_HREFS +`/wohnumfeldverbesserung-beantragen.html`.
- `data/cross-links.json` links+rationale +1 (wohnumfeld, hilfsmittel-pflegekasse, tuerbreiten — care-intern, kein Kauf-Funnel-Cross).
- `research/llms-txt.py` SUMMARIES + SECTION_MAP „Wohnen im Alltag“ +1.
- Zähler: test_articles 41→42, verify_checklists_build RSS 41→42. (test_partner_links A3 ≥38 läuft weiter.)
- SVG `assets/images/wohnberatung-stellen-weg.svg` (nummerierte Marker + Legende, Quellenzeile datiert).

## Deploy/Live (30.11.)
- Commit `a3454ba` (volle SHA a3454ba7f65a3a6873b14ea6cd625189200d881f), Push 8a5adc8..a3454ba fast-forward.
- **CI-Run 46384055692 success** auf voller SHA (`research/wait_ci_wohnberatung_301126.py`).
- **Live-Readback 34/34 PASS** (`research/verify_wohnberatung_live_301126.py`): Deploy-Poll bis 200, robots index,follow, Canonical, 11 Kern-Needles live, 5 Absenzen 0× (4.180/awin/sponsored/Anzeige/noindex), 54 Sups, source-Anker 1–7, FAQ 6, SVG 200, Sitemap (Artikel + 7 Regionen), RSS 42 items, Homepage + llms.txt mit Summary.
- **IndexNow 200 ×2** (/wohnberatung-anlaufstellen.html + Homepage). Skript-Fix dokumentiert: keyLocation = `/indexnow-key.txt` (Dateiname, nicht Key-Name) + `json.dumps` statt `str(dict)`.

## Refresh-Trigger
- § 7a–7c SGB XI (PNOG-Folgen laufen über bestehende Trigger-Kette) — Gesetzestext-Änderungen → Zitate re-verifizieren.
- KBV-Stand (regionales Beispiel; falls Angebot/Träger sich ändert → Abschnitt 4 anpassen).
- digitale-wohnberatung.bayern (Förderungs-Satz + PLZ-Suche, Landesportal — jährlich re-prüfen).
- VZ-Artikel (Kosten-/Anspruchs-Sätze) beim nächsten Care-Refresh mitziehen.
