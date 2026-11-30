# Batch 34: Treppenlift mieten oder kaufen? (30.11.2026) — 43. Ratgeber

## SERP-Gate (30.11.2026, 2 Queries: „treppenlift mieten oder kaufen", „treppenlift kaufen kosten miete vergleich")

**Befund: Intent dicht belegt — Rekalibrierung dokumentiert.** Positionen 1–10 überwiegend kommerziell:
pflege.net (Leadgen-Portal, „Der große Vergleich 2026"), siemer-treppenlifte / bb-treppenlifte / treppenlift-gurus / regional-treppenlift / vdbmedical (Händler), einfach-zum-angebot (Leadgen), pflege.de (Portal), sanier.de, pflege-panorama (Ratgeberportal). Kein SERP-Konkurrent liefert die Entscheidung als **Betroffenen-Fahrplan** mit offengelegter Modellrechnung — stattdessen widersprüchliche Faustregeln (verbatim dokumentiert, je mit Abrufdatum):

- Siemer (Händler): Kauf, wenn Bedarf „länger als 2 bis 3 Jahre"
- pflege.net (Archiv 09.08.2026; Live heute 403/WAF): Miete bei „weniger als drei bis vier Jahre" + **455-B „wieder aktiv"-Claim (STALE)** vs. KfW-Wortlaut heute: „Diesen Zuschuss können Sie nicht mehr beantragen"
- pflege-panorama.de: „Break-even bei rund 44 Monaten" in eigener Beispielrechnung
- **Anrechnungs-Widerspruch:** treppenlift.io „bis 4.180 € – auch bei Miete" GEGEN pflege.net-Tabelle „oft nicht anrechenbar" — kein Portal belegt die Praxis amtlich

**Rekalibrierung:** Artikel bleibt (delegierter Auftrag), kalibriert als Entscheidungs-Ratgeber, der die SERP-Divergenz selbst zum Inhalt macht: Abschnitt 2 = datierte Faustregel-Tabelle mit Interessenlage; Abschnitt 3 = eigene Modellrechnung mit denselben offen erfundenen Werten wie treppenlift-mieten (Break-even 23,6 Monate); Abschnitt 4 = Anrechnungs-Divergenz + 455-B-Stale-Echo-Warnung + KfW 159 vor Vertrag; Abschnitt 7 = 4-Schritte-Pfad; Abschnitt 8 = Checkliste. Keine eigenen Marktpreise; Händler-/Hersteller-/Portalangaben als solche gekennzeichnet.

## Content-Kern (nur aus verifizierten Beständen + heute frisch verifizierten Primärquellen)

- Break-even-Modell 23,6 Monate **identisch aus treppenlift-mieten.json** (Kauf 5.120 € + 130 €/Jahr vs. Miete 1.950 € + 145 €/Monat, erfunden + offengelegt)
- Pflegekassen-Zuschuss 4.180 € (§ 40 Abs. 4) verbatim live gesetze-im-internet („Die Pflegekassen können subsidiär…", „4 180 Euro je Maßnahme", Abs.-7-Fristen 3/5 Wochen)
- KfW 159 vor Vertrag verbatim live kfw.de („Sprechen Sie vor dem Abschluss von Lieferungs- oder Leistungsverträgen oder dem Kaufvertrag mit einem Finanzierungspartner", „Treppenlifte, Senkrecht-, Hebe- oder Plattformlifte installieren", Fachunternehmen/Eigenleistungen)
- KfW 455-B Stopp-Wortlaut verbatim live kfw.de („Diesen Zuschuss können Sie nicht mehr beantragen") — als aktuelles Gegenbeleg gegen die pflege.net-Portalangabe
- TK-Preisanker verbatim live tke-homesolutions.de („Ab 5.300 EUR"/„Ab 10.000 EUR", 50/50-Modell) — Herstellerangaben gekennzeichnet
- § 312g BGB Widerruf + Maßanfertigungs-Ausnahme verbatim live gii
- VZ (Planung) verbatim live (Problemliste, Festpreis/20-%-Regel, BGH-Werkvertrag, Widerrufsbelehrung)
- Gebrauchtkauf-Pfad + Finanzierungs-Pfad über Inline-Links bzw. Related in die Bestandsartikel (keine neuen Preisbehauptungen)

## Quellen (12, alle checked_at 2026-11-30; Evidenz research/evidence/treppenlift-mietkauf-301126/)

1. § 40 SGB XI (gii, live) 2. § 312g BGB (gii, live) 3. KfW 455-B (live) 4. KfW 159 (live) 5. VZ Treppenlifte (live) 6. TK Home (live) 7. TK Finanzierung (live) 8. HIRO mieten (live) 9. treppenlift.io (live) 10. **pflege.net: Live 403/WAF → Wayback-Snapshot 09.08.2026 (200) + SERP-Snippet 30.11. (gleiche Aussagen weiterhin sichtbar); im Artikel ehrlich als Archivprüfung gekennzeichnet** 11. pflege-panorama (live) 12. Siemer (live). Roh-HTML uncommitted; `research/fetch_mietkauf_301126.sh` reproduziert den Abruf.

## Verifikation

- **Quote-Gate ALL PASS** (`research/verify_mietkauf_quotes_301126.py`): 43 Ledger-Verbatim-Zitate je Quellendatei + 68 Artikel-Zitat-Fragmente gegen Quellen-Gesamttext + Zitier-Integrität ([1..12], checked_at 30.11.) + Hygiene (0× Em-Dash, 0× U+00AD, 0× 16.720, 0× awin/sponsored) + Modell-Arithmetik (Break-even 23,6 exakt, 4 Tabellenzeilen, Mindestlaufzeit 870/290/580) + Title 56≤65 / Desc 156≤160. Zitat-Kasus-Korrekturen vor Gate: „2 bis 3 Jahren"→Dativ-Falle (Fragment „2 bis 3" + „drei bis vier"), HIRO-Satz als Vollzitat mit Groß-I, VZ-Problemliste mit Groß-U.
- **Content-Gate ALL PASS** (`research/verify_mietkauf_content_301126.py`, LAUNCH-dist): robots index,follow, kein noindex, Canonical, Title==JSON+Suffix, JSON-vs-HTML 0 fehlend (h1/intro/sections/bullets/3 Tabellen th+cells/paragraphs_after/faq/sources), 60 Zitat-Sups, Anker 1–12, Related exakt [mieten, gebraucht-oder-neu, finanzierung], Early-CTA checklist_top→#abschnitt-8 + compare_top→firmen-vergleich („Miet- und Kaufangebote vergleichen"), 3 Inline-Links, SVG 1100×780 + alt + KI-Caption, JSON-LD Article+Breadcrumb+FAQPage, 15 Kern-Needles, 6 Absenzen 0×.
- **SVG-Gate** (`research/svg_check_mietkauf_301126.mjs`): getBBox-vs-viewBox 0 Overflow, Pairwise Text-Text 0, BOX-BOX 0, Panel-Escape 0 (59 Elemente) + **Vision Runde 1 sauber** (alle Zahlen korrekt, 4 Schritte vollständig, keine Abschnitte).
- **Mobile 390 px 0 px Overflow** (`research/verify_mietkauf_mobile_301126.py`): 3 Tabellen im 346-px-Scroll-Muster, 6 FAQs, 12 Quellen, CTAs korrekt, imgH 246 px (Asset-Route auf lokale dist nach der Batch-33-Lektion).

## Gates (npm-Suite + Batch-Gates)

`npm test` EXIT 0 (build PREVIEW + build:launch + test_site + test_articles **43** + cross_links **43/21** + titles_meta 0 Verletzungen + measurement + Playwright consent **22 passed** + partner A–F **ALL PASS**). `verify_checklists_build` ALL PASS (**RSS 43**, Sitemap-Checklisten unverändert). Hinweis: test_site muss gegen LAUNCH-dist laufen (npm test endet mit PREVIEW-Rebuild; Standalone-Lauf zuvor lief deshalb auf PREVIEW → Fehlalarm „launch build: indexable page without noindex" für alle Artikel — Kein Code-Defekt).

## Renderer/Config (Same-Commit)

- `article-renderer.mjs`: specialMap +1 (`treppenlift-mieten-oder-kaufen` → firmen-vergleich „Miet- und Kaufangebote vergleichen"), INLINE_LINK_HREFS +`/treppenlift-mieten.html` +`/treppenlift-gebraucht-oder-neu.html`.
- `data/cross-links.json` links+rationale +1 (mieten, gebraucht-oder-neu, finanzierung — lift-intern, Modellkonsistenz mit mieten).
- `research/llms-txt.py` SUMMARIES + SECTION_MAP Treppenlift +1.
- Zähler: test_articles 42→**43**, verify_checklists_build RSS 42→**43**.
- SVG `assets/images/treppenlift-mietkauf-entscheidung.svg` (Modell-Panels + Break-even-Streifen + 4-Schritte-Pfad + Hinweisbox, width/height-Attribute, datierte Quellenzeile).

## Deploy/Live-Readback/IndexNow

- Commit `5b0e961` (volle SHA 5b0e961716a56c2c386921709084cb6514e6bfce), Push add2d44..5b0e961 fast-forward (autostash-rebase wegen lokalem dist-Baum).
- **CI-Run 46459830578 success auf voller SHA** (`research/wait_ci_mietkauf_301126.py`, SHA-Literal nachgetragen).
- **Live-Readback 46/46 ALL PASS** (`research/verify_mietkauf_live_301126.py`, öffentliche URL https://zuhausebleiben-kompass.de/treppenlift-mieten-oder-kaufen.html → HTTP 200): Deploy-Poll, robots index,follow, kein noindex, Canonical, 20 Kern-Needles live (23,6 Monate, 4-180-Fragment, KfW-Stopp-Wortlaut, 159-vor-Vertrag, TK-Anker, Faustregeln, Mindestlaufzeit, Checkliste), 5 Absenzen 0×, 67 Sups, Anker 1–12, Related (mieten/gebraucht/finanzierung), 3 Inline-Links, SVG 200, Sitemap (Artikel + 7 Regionen), RSS 43, Homepage-Verlinkung, llms.txt mit Summary, robots.txt. **Needle-Lektion:** Live-Needles müssen die gerenderte Zitatstruktur treffen (Fragment mit „…"), nicht den Gesetzestext-Vollsatz — 1. Lauf 45/46, Needle korrigiert, 2. Lauf 46/46.
- **IndexNow 200 ×2** (/treppenlift-mieten-oder-kaufen.html + Homepage, `research/indexnow_mietkauf_301126.py`).

## Refresh-Trigger

- **KfW-455-B-Stopp-Trigger (bestehend):** Wiederaufnahme/Neustopp → Abschnitt 4 + FAQ 5 mit neuem Datum.
- **pflege.net-Archivbasis 09.08.2026:** bei nächstem Care-/Lift-Durchlauf Live-Seite prüfen (immer noch 403? Archiv-Snippet-Abgleich), sonst Wayback-Timestamp aktualisieren.
- **Faustregel-Divergenz-Tabelle (Abschnitt 2):** Siemer/pflege-panorama/treppenlift.io-Konditionen beim nächsten Lift-Refresh re-prüfen (Zahlen datiert „abgerufen 30.11.2026").
- § 40 SGB XI + § 312g BGB (PNOG-Folgen laufen über bestehende Trigger-Kette).
- TK-Preise (Herstellerangabe) beim Kosten-Artikel-Refresh mitziehen.
