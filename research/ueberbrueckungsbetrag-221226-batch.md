# Batch 37 (2026-12-22, Cron-Lauf 12:20) — Briefing: Überbrückungsbetrag (48. Ratgeber)

## 1. Kandidatenwahl aus eigenen 60d-GSC-Daten + Gate-Verwerfungen

- **Kandidat 1 „Treppenlift Wartung"** („treppenlift wartung kosten" 2/66 + 2/64.5 in 60d, wiederkehrend): SERP-Gate **VERWORFEN** — 8+ dedizierte Ratgeber, mehrere 2026-frisch (docpauli 19.10.2026 mit BetrSichV-Scope + § 309 Nr. 9 BGB-Laufzeitgrenzen; aufzugsanlage/bauheimat auf ADAC/VZ Januar-2026-Basis; treppenliftvergleichsportal mit gii-Verlinkung). Keine erkennbare Verbesserungslücke bei 0 externen Links; zusätzlich rankt treppenlift-kosten (20× Wartung als Kostenposten) bereits schwach auf der Query — Split-Risiko. Die vorbereitete Wartung/Rückbau-Umplanung (18.12, geblockt an GSC-UI-Diagnose) bleibt unberührt.
- **Kandidat 2 „Überbrückungsbetrag" (PNOG § 39 neu)**: **GEWÄHLT.** Neue amtliche Leistungsstruktur ab 01.01.2027 (Ersetzung des Gemeinsamen Jahresbetrags § 42a), neuer Paragraf-Name = frisches SERP-Frame, Inkrafttreten in 10 Tagen. SERP-Feld fragmentiert und teils **sachlich schief**: Namensmix „Überbrückungsbudget/Betrag" (pflege.de nutzt beide, pflegekosten-berechnen „Budget"), Stale-Entwurfssumme 2.285 € (junior-senior, Juni-2026-Entwurf), und mehrere Seiten konfundieren die Topf-Struktur (cockpit-pflege/pflege-dschungel: „gemeinsamer Topf für KZP, VP **und** Akuthilfe" — falsch: der Akut-Anspruch beginnt laut § 39a Abs. 1 erst **01.01.2028**). Verbesserungslücke = amtlich exakte Alt/Neu-Trennung aus dem Gesetzestext.
- Bestand-Kannibalisierung: grep „Überbrückung" nur 2× (je 1 Summary-Satz in verhind-ueberblick + wohnung-anpassen), „Kurzzeitpflege-Zuschlag"/§42a nur 3× im PNOG-Summary des VP-Artikels. Keine dedizierte Seite. ✓

## 2. Rechtsbasis (alle heute frisch aus den Primärtexten, Evidence `research/evidence/pnog-ueberbrueckungsbetrag-221226/`)

- **DS 727/26** Gesetzesbeschluss (pdftotext, 233k chars): § 39 „Überbrückungsbetrag" (PG 2–5 häuslich, **bis zu 3.539 €** je Kalenderjahr, zweckgebunden Nr. 1 Akut-Notdienst § 39a + Nr. 3 Kurzzeitpflege § 42; VP-Zugriff „anteilig" mit Staffel **1.100/1.650/2.375/3.000 €** je PG — „§ 39 Absatz 1 Satz 5"); § 39a Akutsachleistungen mit **„ab dem 1. Januar 2028"** (kritischer Fund — Konkurrenz datiert hier falsch) + 3-Tage-Einschätzung + Übergang bis 30.06.2028; § 39b VP (kein Vorab-Antrag, Erstattung bis Ende Folgejahr, nicht-erwerbsmäßig verwandt = Pflegegeld × 2 Monate); § 38 Satz 4 (halbes Pflegegeld, jetzt auch für § 39a); Nr. 37 = § 42 Neufassung (Akut/Überbrückungssituationen als ausdrücklicher KZP-Anlass); Nr. 38 = Streichung des Dritten Titels (damit § 42a); **Artikel 15 Abs. 1: 01.01.2027**, Abs. 2: einzelne Artikel-Nummern 01.01.2028 (Nr. 32/31/37/38 gehören NICHT dazu → Topf-Struktur 2027 ✓).
- **gii live (22.12.)**: § 42a steht heute auf „Gemeinsamer Jahresbetrag" (3.539 €, seit PUEG 2025) — der ÜBB ist **kein neues Geld**, sondern die Restrukturierung (+ Akut-Weg, VP-Staffel ersetzt „bis zur Höhe des Gemeinsamen Jahresbetrags nach § 42a"). gii § 39/42 Alt-Verbatim; gii § 39a heute = DiPA-Unterstützung (Nummern-Tausch belegt); **kein aktueller § 39b** (404) → Akutsachleistungen sind eine Neuschöpfung.
- **BGBl-Status 22.12.**: drei unabhängige Readbacks (buzer SGB-XI-Änderungen, gii §45b alt/§39b 404, BGBl-Suche letzte Ausgabe Nr. 383 vom 17.12.) — **Verkündung noch nicht nachweisbar**. Artikel trägt den Status ehrlich („beschlossen, Verkündung ausstehend, Stand 22.12.2026").

## 3. Neuer Artikel

`content-ready/ueberbrueckungsbetrag-pflegekasse.json` — 10 Sektionen, 6 FAQs, 7 Quellen (checked_at 21./22.12., BT-Drs [7] bewusst 21.12 = letzter echter Abruf), 1 Tabelle mit note, 10-Punkte-Checkliste, Inline-Link (Whitelist-Ziel hausnotruf-uebernahme, für die PG1-Entlastungsbetrag-Übergangsfrage). Em-Dash 0×, „Kurzzeitpflege-Zuschlag"-Historie bewusst 0× (nicht verbatim-geprüft), Förderbeträge 0×, 0 Partner-Marker. SVG `assets/images/ueberbrueckungsbetrag-topf-struktur.svg` (Topf + 3 nummerierte Wege, Marker-Legend-Pattern, keine Pfeil-Callouts).

## 4. Verifikation

- **Quote-Gate 58/58** (`verify_ueberbrueckungsbetrag_quotes_221226.py`): jedes „..."-Fragment 1:1 im Evidence-Korpus (DS mit gestrippten Seitenkopf-Artefakten „Drucksache 727/26 – N –", gii ISO-8859-1+Entities), Zitier-Integrität [1..7] vollständig belegt, Staffel-Needles Prose-vs-DS (geschützte Leerzeichen), Absenzen, Title 37 ≤39, Desc ≤155.
- **Content-Gate 97/97** (`verify_ueberbrueckungsbetrag_content_221226.py`, LAUNCH-dist): alle JSON-Keys im HTML (incl. table.note als tbl-cap), Related 3 in Config-Reihenfolge, Early-CTA (specialMap) Label+Ziel absolut, Inline-Link, JSON-LD, robots index,follow, Sitemap, llms-full-Fragmente (heading/paragraph/Tabelle/FAQ), Kernzahlen live, Absenzen 0× (Scope bis Quellenliste — Renderer-Chrome „ — geprüft"-Zeilen sind sitewide U+2014 und bewusst ausgenommen).
- **SVG-Gate** (`verify_ueberbrueckungsbetrag_svg_221226.mjs`): 29 Texte, getBBox-viewBox 0 Overflow, pairwise Text-Text 0, Screenshot + Vision-Sichtkontrolle sauber (keine Überlappungen, Zahlen korrekt, Kachel-Inhalte konsistent).
- **Mobile 390 px** (`verify_ueberbrueckungsbetrag_mobile_221226.mjs`): 0 px Overflow, imgH 199 (Assets auf lokale dist geroutet — LAUNCH-404-Artefakt umgangen), FAQ via textContent lesbar (details-collapse), Tabelle im Scroll-Container.
- **npm test EXIT 0**: build+build:launch, test_site, test_articles **48**, cross_links, titles, llms-full (**48 Artikel**, 876.366 chars), measurement, Playwright-Consent **22**, Partner A–F ALL PASS. (Playwright-Browser musste lokal erst neu installiert werden: `npx playwright install chromium`, 99 MB — Maschine hatte keinen Cache; Python-Playwright-Gates deshalb als .mjs auf der Node-Version gebaut.)

## 5. Renderer/Config (Zwei-Stellen-Regel beachtet)

- isCare-Regex +`ueberbrueckungsbetrag` in **article-renderer.mjs UND test_cross_links.py**.
- specialMap +1 („Verhinderungspflege und Tagespflege im Überblick" → verhind-ueberblick).
- cross-links.json links+rationale +2: neuer Artikel + **verhind-ueberblick bekommt erstmals eine eigene Config-Liste** (PNOG-Nachbar-Slot vorne → garantierter Inbound; vorher Pool-basiert alphabetisch mit Off-Topic-Zeilen).
- llms-txt.py SUMMARIES + SECTION_MAP (Pflegegrad-Sektion) +1. test_articles 47→48.

## 6. Deploy/Refresh

- Commit lokal; **Push = Betreiber-Ask** (cron_mode). IndexNow nach Deploy: Artikel + verhind-ueberblick.
- **Trigger NEU:** BGBl-Verkündung des PNOG prüfen (bereits offener Trigger) → dann Quelle [1] um BGBl. 2026 I Nr. X ergänzen, gii § 39/39b re-verifizieren, Status-Satz in S9/FAQ 2 auf „verkündet" umstellen (Gate-Needles erzwingen Datumspflege).
- Trigger bestehend: 01.01.2027 (§61-Zuzahlungen Gegenwartsform, PNOG-Inkrafttreten-Refresh inkl. ÜBB-Seite), MV-RL 31.12.2026, KfW-455-B.
