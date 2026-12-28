# Förderstatus-Prüfung: Offizielle Quellen gegen Live-Content

# Prüflauf-Einträge: neuester oben, Marker "AKTUELL" wandert mit.

## Prüflauf 28.12.2026, 12:30–13:20 CET (cron, autonomous) — AKTUELL

**Ergebnis in einem Satz:** 51 der 53 Quell-Assertionen PASS; die 2 FAILs sind **real** — die KfW-Produktseite 455-B wurde zwischen 21.12. und 25.12. umgeschrieben und trägt den bisherigen Content-Begründungen nicht mehr: „ausgeschöpft" (Begründung) und „Laufende Anträge nicht betroffen" sind vom Quelltext verschwunden, die 2027-Formulierung ist von rein konditional zu **bestätigt** gewechselt („Antragstellung ist auch in 2027 wieder möglich"). Daraus heute **15 belegte Prosa-Korrekturen in 6 Ratgebern** + 52 checked_at-Bumps (26 Dateien) + 8 sichtbare Datumswerte. § 40 SGB XI, KfW 159, BMG, NRW.BANK, StMB, § 35a EStG, DRV: unverändert (alle Assertionen PASS).

**455-B-Quelltext-Historie (Evidence-Diff, nicht Notizen):** 21.12-Evidenz enthält „ausgeschöpft" 1×, „Laufende Anträge nicht betroffen" 1×, „Sollten im Jahr 2027"-Konditional, 0× „Verlauf des Jahres 2027". Die 25.12-Kopie (`pnog-bgbl-readback-251226/kfw_455_251226.html`) und der 28.12-Abruf sind **byte-identisch** (19.271 Zeichen nach Cleaning): seit dem Umbruch steht dort — „Antragstellung ist auch in 2027 wieder möglich … Im Rahmen der Aufstellung des Bundeshaushalts 2027 wurden wieder Bundesmittel für das Programm bereitgestellt. Es wird derzeit geprüft, inwiefern die Förderbestimmungen für einen Förderstart im Jahr 2027 angepasst werden. **Die Förderung startet daher erst im Verlauf des Jahres 2027.**" Weiterhin belegt: Stopp-Verbatim „Diesen Zuschuss können Sie nicht mehr beantragen", „noch nicht mit Ihrem Vorhaben begonnen", reserviert-Context („Die dafür erforderlichen Bundesmittel wurden bereits mit Förderzusage für Sie reserviert" — im Auszahlungs-Ablauf für erteilte Zusagen). **Kein Betrag/Konditionstext auf der Seite** („4.000"/„4 000"/„Bundeshaushalt 2027"-Needle-Counts: 0/0/0 im bereinigten Text; der Bundeshaushalt-Satz existiert, aber nur als oben zitiertes Verbatim — Konditionen-Wache bleibt).

**Wichtig für die 01.01.-Einheit (Handover, weil ready-to-fire-010127.md gerade WIP einer Parallel-Session ist):**
1. Der Ratgeber-Teil des §5-Fall-a-Sweeps ist **heute erledigt** (dieser Commit) — verbleibend für den Sweep: **10 Region-Dateien** (data/region-*.json: Konditional-Sätze „Sollten im Jahr 2027 erneut Bundesmittel …" + „ausgeschöpft ist"-Intro-Formulierungen + Bayern/NRW-Sonderzeilen) und `data/content.json` (bewusst Convention-konform nicht angefasst) + Gist `e74e6705`.
2. Jeder Ersatz-Text muss die Nuance **„Förderstart erst im Verlauf des Jahres 2027"** tragen — NICHT „ab 01.01.2027 wieder möglich" (die 25.12-Notiz hatte diesen Satz im Verbatim ausgespart; er steht seit dem Umbruch auf der Seite).
3. Konditionen/Beträge beim Sweep erst live prüfen; ohne Beleg Mengen offen lassen (Präzedenz wie gehabt).

**Belegte Korrektur je Datei (Quelle: fix_kfw455_falla_281226.py, 15 Replacements):**
- `treppenlift-zuschuss.json` ×7 (Ampel-Tabelle 455-B-Zeile, Planungstabelle ×2, Hauptstatus-Block §4, reserviert-Absatz, 2027-Absatz „bestätigt, aber erst im Verlauf 2027", FAQ)
- `bad-umbau-barrierefrei.json` ×3 (Tabelle, Vergleichsabschnitt, FAQ — vorher „Stand vom 2. Dezember 2026"-Snapshots)
- `bodengleiche-dusche-altbau.json` ×2, `wanne-zur-dusche.json` ×1, `wohnumfeldverbesserung-beantragen.json` ×1, `badumbau-kosten.json` ×1 (Konditional-Satz ersetzt)
- `treppenlift-mieten-oder-kaufen.json`: **kein Prosa-Eingriff** — nur Stopp-Verbatim-Daten-Bumps (Verbatim weiterhin live belegt)
- Entfernte Claim-Klassen: „ausgeschöpft(e)"-Begründung als aktueller Stand (6×), „Laufende Anträge werden (weiter) bearbeitet" (4×), konditionale/bestreitende 2027-Sätze („nicht zugesagt", „keine bestätigte Wiederöffnung", „falls 2027 erneut …", „hängt von neuen Bundesmitteln ab") (5×). Ersetzt durch: Stopp-Verbatim + bestätigte Wiederöffnung 2027 + Verlauf-2027-Timing + reserviert-für-erteilte-Zusagen. Keine Beträge erfunden (keine live).

**Verifiziert am 28.12.2026 (52 curl-Assertionen, Belege `research/evidence/foerder-281226-*.html`):**
- **§ 40 SGB XI**: 15/15 PASS — alle §40-Needles unverändert inkl. „4 180 Euro je Maßnahme"/„16 720 Euro"/Fußnote 1.1.2025; „2027"-Treffer: 0 → PNOG berührt § 40 weiterhin nicht.
- **KfW 455-B**: 5/7 PASS, 2 FAIL = die o. g. verschwundenen Altwortlaute (Beweis des Umbruchs, kein Verifikationsfehler).
- **KfW 159**: 11/11 PASS — unverändert inkl. Mieter-Elegibilität + Kombinations-FAQ; statischer Abruf weiter Platzhalter „ab -,-- %" (Zins-Readback im Browser diesmal nicht gefahren — nur curl-Lauf; Zins-Serie 09.11 3,19 → 16.11–14.12 3,00 → 21.12 2,92 bleibt, nächster Browser-Readback beim 01.01-Lauf).
- **BMG Zuschüsse Wohnungsanpassung**: 4/4 + 2.090 € ✓ + Zinspassage „ab 2,19 Prozent (Stand: 10. Juli 2025)" unverändert ✓ → Artikel-Zitat `hilfsmittel-dusch-wc` bleibt korrekt.
- **NRW.BANK** 220.000 €/„insgünstige Darlehen" ✓, **StMB** 10.000/leistungsfrei/Baudarlehen ✓, **§ 35a EStG** 5/5 ✓, **DRV www** 4/4 ✓.

**Link-Status:** 315/327 distinct URLs HTTP 200 (`research/check_foerder_links_281226.py`, Scope jetzt inkl. verwaltung.bund.de-URLs). 12 Fails, je 1 Retry: pflege.net ×4 + bundesgerichtshof.de ×3 + recht.bund.de ×2 (403 ganze Domain = Bot-Wall, bekannt), rehadat-gkv.de ×2 (503, bekannt), **fliesenwerker.de ×1 (403, NEU)** — Homepage + FAQ + Sibling alle 403 = ganze-Domain-Bot-Wall, kein Link-Rot; Link bleibt mit altem checked_at, Residential-Re-Check beim nächsten Lauf. **verwaltung.bund.de heute 200** (21.12-503-Re-Check-Pflicht geschlossen). VZ-PDF-Fix vom 21.12 hält (200).

**Geänderte Dateien:** 26 × `content-ready/*.json` (52 checked_at → 2026-12-28; sichtbare Bumps: badumbau-kosten FAQ ×1, mieten-oder-kaufen ×2, zuschuss „Status am 28.12.2026" + 4 Prosa-Zeilen; die Prosa-455-B-Korrekturen oben) + `research/` (Skripte/Logs/Evidenz 281226). **Bewusst nicht angefasst:** data/content.json (Altentwürfe, Convention), 10 Region-Dateien (01.01.-Sweep, Handover oben), Gesamt-„Quellenstand: 30. November 2026."-Zeilen (zitieren §554 BGB, heute nicht neu geprüft), §554/§20 WEG/DIN-Portale/GKV-PDFs/pflege.net/BGH/recht.bund/rehadat/fliesenwerker (heute nur Link-Klassifikation).

**Build/Test:** `npm test` EXIT 0 (build + build:launch + test_site + test_articles + cross_links + titles_meta + llms + measurement + Consent-Playwright 22 + Partner A–F ALL PASS). Diff-Sanity: nur Claim-/Datumszeilen geändert.

**Kein Push:** `git push` durch `approvals.cron_mode` blockiert (Remote-Write-Guard) — Commit `4a510e9` liegt lokal auf `main` und wartet auf den Betreiber-Push; erst danach CI + Live-Readback. Live-Stand heute gecheckt: zuschuss/wanne/bad-umbau alle HTTP 200, `index,follow`, weiterhin 21.12-Daten (erwartet — 28.12-Korrektur noch nicht deployed).

## Prüflauf 21.12.2026, 12:30–13:55 CET (cron, autonomous)

**Ergebnis in einem Satz:** Alle förderrelevanten Zahlen und Rechtsaussagen des Live-Contents stimmen zum Quellenstand vom 21.12.2026 — **null sachliche Abweichungen** (52 curl-Volltext-Assertionen PASS, Browser-Check 455-B 6/6 sichtbar + 159 5/5, Link-Check 296/309 — 13 Fails, davon 12 bekannte/serverseitige Klassifikationen + **1 echter Link-Rot → VZ-PDF-Quellen-Fix als einziger Content-Fix**). Zusätzlich **3 KfW-Zitier-URL-Fixes** (1 real defekt abgeschnitten, 2 kosmetisch). Geändert wurden: 49 × `checked_at` → 2026-12-21 (25 Dateien), 15 sichtbare Prüfdatumsangaben „14.12 → 21.12.2026", 4 URL-/Quellen-Fixes. **Kein Push: cron_mode blockiert Remote-Write — Commit wartet lokal auf Betreiber-Push** (zusammen mit stranded `dd5b29d`).

**Vorlauf/Kontext:** Nach dem 429-Tod des 07.12-Laufs und dem ungepushsten 14.12-Lauf hat der Betreiber den 14.12-Stapel inzwischen gepusht (`b6fd639` + `4b5a2b6` in origin/main) — **heutiger Live-Readback bestätigt die 14.12-Förderdaten LIVE** (`research/live_readback_foerder_211226.py`, 7/7 PASS: money-page „Status am 14.12.2026" ×1 + „14. Dezember" ×7 + „geprüft 2026-12-14" ×6, badumbau-kosten „geprüft am 14.12.2026" ×3, mieten-oder-kaufen ×2, wohnumfeld ×1, alle robots `index,follow`) — damit ist der 14.12-Pending-Readback **geschlossen**. Neu unpushed: `dd5b29d` (hausnotruf PNOG-Entlastungsbetrag-Flip der Parallel-Session, 21.12, „Deploy via Push (Betreiber-Ask)").

**Verifiziert am 21.12.2026 (Belege `research/evidence/foerder-211226-*.html`, Skripte `research/fetch_foerder_211226.py` / `verify_foerder_211226.py`, Logs je `*.log`):**
- **§ 40 SGB XI** (gesetze-im-internet, ISO-8859-1): 15/15 PASS — Abs. 2 „42 Euro" ✓, Abs. 3 „zehn vom Hundert, höchstens jedoch 25 Euro je Pflegehilfsmittel" ✓, Abs. 4 „subsidiär"/Zweckformel/„4 180 Euro je Maßnahme"/Ganzsatz-verbatim/„16 720 Euro"/anteilig ✓, Abs. 7 „drei Wochen"/„fünf Wochen"/„als genehmigt" ✓, Fußnote „ab dem 1.1.2025" ✓ — unverändert. **Seite enthält 0× „2027"** → PNOG (BR-Zustimmung 18.12., Kraft 01.01.27) berührt § 40 nicht; Werte laufen über die §30-Bek. (1.1.2025) unverändert weiter.
- **KfW 455-B**: 7/7 PASS (curl) + 6/6 im Browser sichtbar — Antragstopp inkl. Money-Page-Verbatim, „ausgeschöpft", „Laufende Anträge nicht betroffen", „reserviert", 2027-Satz **weiterhin rein konditional** („Sollten im Jahr 2027 erneut Bundesmittel … bereitgestellt werden" — kein Neustart-Hinweis, keine Ankündigung), „noch nicht mit Ihrem Vorhaben begonnen". KfW-455-B-2027-Trigger: **weiterhin offen, Seite unverändert**.
- **KfW 159**: 11/11 PASS (curl) + 5/5 Browser (1 sichtbar, 4 Akkordeon/DOM) — 50.000 €/WE, Haushaltsvorbehalt, kein Rechtsanspruch, Fachunternehmen, „vor dem Abschluss von Lieferungs- oder Leistungsverträgen", Treppenlifte (FB 3), Kombinations-Ausschluss-FAQ, mietwohnung-Verbatim, Mieter-Elegibilität „Privatpersonen (Eigentümer/innen und Mieter/innen, unabhängig vom Alter)", Nachfinanzierungs-Ausschluss — unverändert. Statischer Abruf weiterhin Platzhalter „ab -,-- %".
- **BMG Zuschüsse Wohnungsanpassung**: 4/4 PASS + 2.090 € Wohngemeinschaft ✓ + Zinspassage unverändert: „…zinsvergünstigte Kredite ab 2,19 Prozent (Stand: 10. Juli 2025) bis zu einer Höhe von 50.000 Euro…" → Artikel-Zitat `hilfsmittel-dusch-wc` bleibt exakt korrekt.
- **NRW.BANK** „Zinsgünstige Darlehen bis 220.000 €" (case-robust) ✓, **StMB Bayern** „10.000/leistungsfrei/Baudarlehen" ✓, **§ 35a EStG** 5/5 PASS (20 % / 1 200 € / Abs. 3 S. 2 verbatim / Arbeitskosten / Rechnung+Konto) ✓, **DRV Berufliche Reha** (www-Form) 4/4 Verbatim ✓.

**159-Zins-Beobachtung (seit 09.11.):** Browser-Check heute: **NEU „Zinssatz: ab 2,92 % effektivem Jahreszins"** — Reihe: 09.11. 3,19 % → 16.11./23.11./30.11./14.12. 3,00 % → 21.12. 2,92 %. Volatilität erneut bestätigt (dynamisch, ohne Ankündigung änderbar). Kein Content-Bezug: Ex-post-Grep „2,92/3,00/3,19" in content-ready leer — kein Artikel nennt einen konkreten KfW-Zins.

**KfW-Zitier-URL-Fixes (3):** Der Link-Inventory-Grep deckte drei Abweichungen von der 02.11-Kanonikalisierung auf — alle in Artikeln, die NACH dem 02.11-Lauf entstanden (badumbau-kosten 17.11., badumbau-mietwohnung 11.12.) und nie normalisiert wurden: (1) **badumbau-kosten [4]: abgeschnittene URL** `…Altersgerecht-Umbauen-(159` (ohne `)/`) — KfW fängt sie per Doppel-Redirect (301 → http-Zwischenschritt → 200 auf Kanonikalform), funktional aber fehlerhaft zitiert + unnötige Redirect-Kette → normalisiert auf Umlaut+Slash, `checked_at` 17.11. → 21.12. (2) badumbau-kosten [3] 455-B encodiert → Umlaut (02.11-Präzedenz). (3) badumbau-mietwohnung [6] 159 encodiert → Umlaut+Slash. Alle drei Kanonikal-Ziele heute per curl+Browser verifiziert.

**VZ-PDF-Link-Rot-Fix (der eine echte Content-Änderung heute):** `treppenlift-mietwohnung` [5] zitierte das VZ-PDF „Entscheidungshilfe für den Erwerb von Treppenliften" — heute **404**; die einzige gefundene Neu-URL der Suchmaschine (2020-06/Checkliste…) ebenfalls 404. Wayback-Snapshot 05.08.2025 existiert (Beleg des Wortlauts: „In einem gemeinschaftlichen Treppenhaus müssen die Miteigentümer oder andere Mieter vor Einbau ebenfalls zustimmen."). Die lebende VZ-10711-Seite trägt die Aussage nur **abgeschwächt** („kann es sein, dass Sie die Zustimmung der Miteigentümer:innen oder des Vermieters brauchen"); treppenliftwissen/pflege.de tragen sie nicht. **Fix nach 23.11-Präzedenz** (`research/fix_vz_pdf_and_renumber_211226.py`, atomar, Zähler-Assertions): Quelle [5] gelöscht (7→6 Quellen), Single-Pass-Renumber [6]→[5]/[7]→[6] (20 Textsups), 3 Textstellen auf die **Primärquelle § 20 Abs. 2 WEG** präzisiert — intro („…zusätzlich die Zustimmung der übrigen Wohnungseigentümer.[2]"), Abschnitt 1 (Paraphrase statt PDF-Wortzitat: Zustimmung der übrigen Wohnungseigentümer § 20 Abs. 2 WEG + Vermieter-Erlaubnis [1][2]), Checkliste-Bullet ([5]→[4], VZ-10711 als Praxis-Hinweis, checked_at → 21.12) — das unbelegbare PDF-Echo „oder anderen Mieter" entfällt (keine lebende Quelle, juristisch auch unpräzise); heute 200-gecurlte VZ-10711/10711-Belege `foerder-211226-vz-treppenlift-10711.html` + Wayback-URL im Ledger.

**Link-Status:** 296/309 distinct URLs HTTP 200 (`research/check_foerder_links_211226.py`, Log; Scope 47 Artikel, 309 URLs — Prüffläche +12 durch PNOG-/KfW-Quellen der Parallele-Läufe). Die 13 Fails, je 1 Retry: **pflege.net ×4 (403 ganze Domain)**, **bundesgerichtshof.de ×3 (403)**, **recht.bund.de ×2 (403)**, **rehadat-gkv.de ×2 (503)** — bekannte Klassifikationen. **Neu: verwaltung.bund.de ×1 (503, auch Homepage 503 = ganze Domain, serverseitig)** — Link bleibt mit altem checked_at, Re-Check beim nächsten Lauf. **VZ-PDF 404 → heute behoben (s. o.).**

**Geänderte Dateien:** 25 × `content-ready/*.json` — 49 `checked_at` → 2026-12-21 (Scope §40/§35a/455-B/159/BMG-wohnanp/NRW/StMB/DRV-www, identisch zum 14.12-Lauf; neu in Scope: die §40-Zitate in hausnotruf-uebernahme + hausnotruf-mobil — die 42-€-Verbrauchsgrenze (Abs. 2) ist heute 15/15 belegt; 2 sichtbare Datumswerte in hausnotruf-Dateien nicht angerührt) + 15 sichtbare Prüfdatumsangaben → „21.12.2026"/„21. Dezember 2026" (badumbau-kosten ×2, mieten-oder-kaufen ×2, money-page „Status am 21.12.2026" ×1 + 6 Zeilen inkl. JSON-LD-Spiegel, bodengleiche ×2, wanne ×1, wohnumfeld ×1) + 4 URL-/Quellen-Fixes. **Bewusst NICHT hochgesetzt** (Gesamt-Quellenstand-Zeilen + heute nicht inhaltlich re-verifizierte Quellen): money-page „Quellenstand: 30. November 2026." + bad-umbau „Quellenstand: 30. November 2026." (zitieren §554 BGB, checked_at 2026-10-19), §554 BGB (2026-10-19) / §20 WEG (2026-10-29) selbst, DIN-Portale, GKV-PDFs, pflege.net/rehadat/BGH/recht.bund/verwaltung.bund (heute nur Link-Klassifikation), historische Datumsaussagen (TK-Preise, konstruktionsfuhrer-Eigenstand). `data/content.json` unangetastet (Altentwürfe, Renderer überschreibt).

**Build/Test:** `npm test` EXIT 0 nach allen Edits (volle Suite: build + build:launch, test_site, test_articles, test_cross_links, test_titles_meta, llms, measurement, Consent-Playwright, Partner-Gates A–F ALL PASS). **Live-Readback:** 14.12-Daten live bestätigt (s. o.); die 21.12-Bumps sind noch **nicht** live (erwartet — Push durch cron_mode blockiert).

**Lessons:** (1) Eine im Quell-JSON **abgeschnittene** Markdown-URL kann monatelang unentdeckt bleiben, wenn der Link-Check sie via großzügiger Ziel-Domain-Redirect als 200 klassifiziert und der Bump-Fragment-Needle sie (fehlende schließende Klammer) nie matcht — der Alt-`checked_at` (2026-11-17 vs. 2026-12-14 der Geschwister) war das einzige Sichtbarkeitssignal; bei jedem neuen Artikel nach URL-Normalisierungs-Läufen kurz die Quell-URLs gegen die Kanonikal-Liste prüfen. (2) sources-Titelpräfixe sind artikelweise inkonsistent (mit/ohne `[n]`-Präfix) — Fix-Skripte dürfen Titelformate nicht als gegeben annehmen (heutiger Erstlauf-Abort durch falsche Anker-Annahme; atomar, kein Halbleak).


**Ergebnis in einem Satz:** Alle förderrelevanten Zahlen und Rechtsaussagen des Live-Contents stimmen zum Quellenstand vom 14.12.2026 — **null sachliche Abweichungen** (53 curl-Volltext-Assertionen PASS, Browser-Check 455-B 6/6 sichtbar + 159 9/9 DOM nach U+00AD-Normalisierung, Link-Check 285/297 — 12 Fails, alle bekannte Bot-Wall/503-Klassifikationen + 1 transienter dguv-000, der direkt 2× HTTP 200 replizierte). Geändert wurden nur Prüfdaten: 46 × `checked_at` → 2026-12-14, 14 sichtbare KfW/BMG-Prüfdatumsangaben „30.11. → 14.12.2026". **Kein Push: cron_mode blockiert Remote-Write — Commit wartet lokal auf Betreiber-Push** (zusammen mit stranded `4b5a2b6`).

**Vorlauf (Kontext):** Der 07.12-Lauf starb an einem HTTP-429 (LLM-Rate-Limit) ohne jede Spur im Repo — kein Ledger-Eintrag, kein Commit; dies ist der erste Lauf seit zwei Wochen. Vor den Content-Edits wurde der **stranded Commit `4b5a2b6`** der Parallel-Session (14.12 morgens, Vermittlungs-Prosa-Sweep, unpushed) per Skill-Pflicht übernommen: Full-`npm test` auf HEAD **EXIT 0** (489 s, Consent 22 + Partner A–F ALL PASS) — Adoptions-Acceptance erbracht; der Push-Teil der Adoption ist durch denselben cron_mode-Guard blockiert (s. o.).

**Verifiziert am 14.12.2026 (Belege `research/evidence/foerder-141226-*.html`, Skripte `research/fetch_foerder_141226.py` / `verify_foerder_141226.py`, Log `verify_foerder_141226.log`):**
- **§ 40 SGB XI** (gesetze-im-internet, ISO-8859-1): 15/15 PASS — Abs. 2 „42 Euro" ✓, Abs. 3 „zehn vom Hundert, höchstens jedoch 25 Euro je Pflegehilfsmittel" ✓, Abs. 4 „subsidiär"/Zweckformel/„4 180 Euro je Maßnahme"/Ganzsatz-verbatim/„16 720 Euro"/anteilig ✓, Abs. 7 „drei Wochen"/„fünf Wochen"/„als genehmigt" ✓, Fußnote „ab dem 1.1.2025" ✓ — unverändert.
- **KfW 455-B**: 7/7 PASS (curl) + 6/6 im Browser sichtbar — Antragstopp inkl. Money-Page-Verbatim, „ausgeschöpft", „Laufende Anträge nicht betroffen", „reserviert", 2027 (bedingt), „noch nicht mit Ihrem Vorhaben begonnen". **Kein Neustart-Hinweis**: einziger „2026"-Treffer = Copyright-Footer.
- **KfW 159**: 11/11 PASS (curl) + 9/9 Browser-DOM (normiert) — 50.000 €/WE, Haushaltsvorbehalt, kein Rechtsanspruch, Fachunternehmen, „vor dem Abschluss von Lieferungs- oder Leistungsverträgen", Treppenlifte, Kombinations-Ausschluss-FAQ, Nachfinanzierungs-Ausschluss, + **beide Mieter-Needles des neuen Artikels badumbau-mietwohnung** („Privatpersonen (Eigentümer/innen und Mieter/innen, unabhängig vom Alter)" + Kombinations-FAQ-Verbatim „Wird eine Maßnahme (z. B. Badumbau)…"). Canonical = zitierte Umlaut+Slash-Form. Browser-DOM trägt die Soft-Hyphens als U+00AD-Zeichen (statisches HTML als `&shy;`-Entity) — Normierung beider Seiten ist Bedingung für echte Assertionen.
- **BMG Zuschüsse Wohnungsanpassung**: 4/4 PASS + 2.090 € Wohngemeinschaft ✓ + **Zinspassage unverändert**: „…zinsvergünstigte Kredite ab 2,19 Prozent (Stand: 10. Juli 2025) bis zu einer Höhe von 50.000 Euro…" → Artikel-Zitat `hilfsmittel-dusch-wc` bleibt exakt korrekt.
- **NRW.BANK** (Eigentumsförderung – Modernisierung): „Zinsgünstige Darlehen bis 220.000 €" verbatim ✓ (Headline mit großem Z — Needle case-robust).
- **StMB Bayern**: „10.000" + „leistungsfrei" + „Baudarlehen" ✓.
- **§ 35a EStG** (badumbau-kosten): 5/5 PASS — „um 20 Prozent…", „höchstens jedoch um 1 200 Euro", Abs. 3 Satz 2 verbatim, „gilt nur für Arbeitskosten", Rechnung/Konto.
- **DRV Berufliche Reha** (ohne-pflegegrad [20], www-Form): 4/4 Verbatim-Zitate PASS.

**Prüffläche 42–46 (neu seit 30.11.: wohnberatung-anlaufstellen, treppenlift-mieten-oder-kaufen, rollator-versicherung-haftpflicht, treppenlift-kurvige-treppe, badumbau-mietwohnung):** **keine neuen Förderquellen**; alle Förder-Claims (§40 4.180/16.720/drei Wochen/subsidiär, 455-B-Stopp-Verbatim, 159 Fachunternehmen/vor Abschluss/Treppenlifte/Mieter-Elegibilität) laufen über denselben Needle-Satz und sind heute PASS. HIRO-Hersteller-Claim („ab Pflegegrad 1 bis zu 4.180") und TK-Ab-Preise sind Quellen-eigene Herstellerangaben mit eigener Abruf-Datierung (09.12./11.12.) — bewusst nicht angetastet.

**159-Zins-Beobachtung (seit 09.11.):** Browser-Check heute: **weiterhin „Zinssatz: ab 3,00 % effektivem Jahreszins"** — unverändert zu 16.11./23.11./30.11. (09.11.: 3,19 %). Statischer Abruf zeigt weiterhin den Platzhalter „ab -,-- %" (client-seitig gerendert). Kein Content-Bezug: Kein Artikel nennt einen konkreten KfW-Zins.

**False-FAIL-Lesson (Needle-Case):** Der NRW.BANK-Claim steht auf der Quelle als **Headline „Zinsgünstige Darlehen bis 220.000 €" (großes Z)**; ein kleingeschriebener Needle `zinsgünstige Darlehen` permanent-FAILed. Fix wie im 30.11-Lauf: case-robuster Substring-Needle `insgünstige Darlehen` — Needles müssen beidseitig case-normalisiert werden.

**Link-Status:** 285/297 distinct URLs HTTP 200 (`research/check_foerder_links_141226.py`, Log; Scope 46 Artikel, neu inkl. deutsche-rentenversicherung). Die 12 Fails, je 1 Retry geprüft: **pflege.net ×4 (403 ganze Domain = Bot-Wall)**, **bundesgerichtshof.de ×3 (403 ganze Domain)**, **recht.bund.de ×2 (403 ganze Domain)**, **rehadat-gkv.de ×2 (503 ganze Domain)** — alles bekannte Klassifikationen, kein Link-Rot. **Neu: dguv.de ×1 (000 im Batch)** — direkte Re-Probes **2× HTTP 200** → transient (Egress-Flackern), kein Rot (Link bleibt mit altem checked_at).

**Geänderte Dateien:** 24 × `content-ready/*.json` — 46 `checked_at` → 2026-12-14 (Scope: §40, §35a, 455-B, 159, BMG, NRW.BANK, StMB, DRV-www; **bewusst nicht** hochgesetzt: §554 BGB „2026-10-19", DIN-Portale, GKV-PDFs, pflege.net/rehadat/recht.bund/BGH (heute nur Link-Klassifikation), Gesamtdisclaimer „2. November" in wohnumfeldverbesserung) + **14 sichtbare Prüfdatumsangaben** → „14.12.2026"/„14. Dezember 2026" (badumbau-kosten ×2 „geprüft am", mieten-oder-kaufen ×2, money-page Ampel-Header „Status am 14.12.2026" ×1 + 6 Fließtext/FAQ-Zeilen, bodengleiche ×2, wanne ×1 — jede Zeile nur soweit ihre je referenzierte Quelle heute curl+browser geprüft wurde). **Bewusst NICHT hochgesetzt** (Gesamt-„Quellenstand:"-Zeilen mit Artikel-Scope, kein Überclaiming, Oct-26-Präzedenz): money-page „Quellenstand: 30. November 2026." (zitiert auch §554 BGB, checked_at 2026-10-19) und bad-umbau „Quellenstand: 30. November 2026." `data/content.json` unangetastet (Altentwürfe, Renderer überschreibt).

**Build/Test:** `npm test` EXIT 0 nach den Bumps (volle Suite: build + build:launch, test_site, test_articles, test_cross_links, test_titles_meta, llms, measurement, Consent-Playwright 22, Partner-Gates A–F ALL PASS). Diff-Sanity: 60/60 symmetrische Datumszeilen, 0 Fremdzeilen. Dist-Readback (LAUNCH): money-page „Status am 14.12.2026" ×1 + „14. Dezember 2026" ×7 (6 Prosa + 1 JSON-LD-Spiegel), badumbau-kosten ×3 (2+1), mieten ×2, bodengleiche ×3 (2+1), wanne ×1, bad-umbau ×0 (Quellenstand-Zeile bleibt 30.11), „geprüft 2026-12-14"-Footer auf 24 Seiten, robots aller geprüften Seiten `index,follow`.

**Kein Deploy/Kein Push:** `git push` ist in diesem Cron-Kontext durch `approvals.cron_mode` blockiert (Remote-Write-Guard; Guard-Anweisung: nicht über einen anderen Weg wiederholen). Der Commit liegt **lokal** auf `main` auf dem ebenfalls unpushed stranded `4b5a2b6` und wartet auf den Betreiber-Push; erst danach CI + Live-Readback der 14.12-Daten. Live-Stand heute gecheckt: alle 6 betroffenen Seiten HTTP 200, `index,follow`, weiterhin mit 30.11-Daten (erwartet — Bumps noch nicht deployed).

---

## Prüflauf 30.11.2026, 08:20–08:45 CET (cron, autonomous)

**Ergebnis in einem Satz:** Alle förderrelevanten Zahlen und Rechtsaussagen des Live-Contents stimmen zum Quellenstand vom 30.11.2026 — **null sachliche Abweichungen** (49 curl-Volltext-Assertionen PASS, Browser-Check 11/11, Link-Check 242/254 HTTP 200 — 12 Fails, davon 11 Domain-weite Bot-Wall/503-Klassifikationen und 1 Egress-TLS-Fall → **1 kosmetischer URL-Normalisierungs-Fix als einziger Content-Fix**). Geändert wurden: DRV-Zitier-URL → www-Form, 38 × `checked_at` → 2026-11-30, 9 sichtbare KfW-Abrufdaten „23. → 30. November 2026" + Ampel-Header „Status am 30.11.2026".

**DRV-URL-Fix (der einzige Content-Fix heute):** `treppenlift-foerderung-ohne-pflegegrad` [20] zitierte die **Nicht-www-Form** `https://deutsche-rentenversicherung.de/DRV/DE/Reha/Berufliche-Reha/berufliche-reha.html` — diese scheitert von unserem Egress am TLS-Handshake (curl 000, wiederholt), während die **www-Form direkt 200** antwortet (kein Redirect; canonical = www-Form ohne Trailing Slash). Vor der Normalisierung wurden die **4 Verbatim-Zitate** des Artikels inhaltlich auf der www-Form geprüft: „Um- und Ausbau Ihres Wohnbereichs", „Ihren Arbeitsplatz möglichst barrierefrei und selbständig zu erreichen", „nicht in erster Linie einer besseren Lebensqualität dienen", „vor der Haus- bzw. vor der Wohnungstür" — **4/4 PASS** (Belege `research/verify_drv_301126.py` + `foerder-301126-drv-berufliche-reha.html`). Kosmetischer Zitier-Fix wie die KfW-Kanonikalisierung am 02.11., kein Inhaltsfehler; `checked_at` → heute.

**Verifiziert am 30.11.2026 (Belege `research/evidence/foerder-301126-*.html`, Skripte `research/fetch_foerder_301126.py` / `verify_foerder_301126.py`, Logs je *.log):**
- **§ 40 SGB XI** (gesetze-im-internet, ISO-8859-1): 15/15 PASS — Abs. 2 „42 Euro" ✓, Abs. 3 „zehn vom Hundert, höchstens jedoch 25 Euro je Pflegehilfsmittel" ✓, Abs. 4 „subsidiär"/Zweckformel/„4 180 Euro je Maßnahme"/Ganzsatz-verbatim/„16 720 Euro"/anteilig ✓, Abs. 7 „drei Wochen"/„fünf Wochen"/„als genehmigt" ✓, Fußnote „ab dem 1.1.2025" ✓ — unverändert.
- **KfW 455-B**: 7/7 PASS (curl) + 6/6 im Browser sichtbar — Antragstopp inkl. Money-Page-Verbatim, „ausgeschöpft", „Laufende Anträge nicht betroffen", „reserviert", 2027 (bedingt), „noch nicht mit Ihrem Vorhaben begonnen". **Kein Neustart-Hinweis**: einziger „2026"-Treffer = Copyright-Footer.
- **KfW 159**: 9/9 PASS (curl) + 5/5 Browser (1 sichtbar, 4 Akkordeon/DOM) — 50.000 €/WE, Haushaltsvorbehalt, kein Rechtsanspruch, Fachunternehmen, vor Vertragsabschluss, Treppenlifte, Kombinations-Ausschluss, Nachfinanzierungs-Ausschluss. Canonical = zitierte Umlaut+Slash-Form.
- **BMG Zuschüsse Wohnungsanpassung**: 4/4 PASS + 2.090 € Wohngemeinschaft ✓ + **Zinspassage unverändert**: „…zinsvergünstigte Kredite ab 2,19 Prozent (Stand: 10. Juli 2025) bis zu einer Höhe von 50.000 Euro…" → Artikel-Zitat `hilfsmittel-dusch-wc` bleibt exakt korrekt.
- **NRW.BANK** (Eigentumsförderung – Modernisierung): „220.000" + „zinsgünstige Darlehen" verbatim ✓.
- **StMB Bayern**: „10.000" + „leistungsfrei" + „Baudarlehen" ✓.
- **§ 35a EStG** (badumbau-kosten): 5/5 PASS — „um 20 Prozent…", „höchstens jedoch um 1 200 Euro", Abs. 3 Satz 2 verbatim, „gilt nur für Arbeitskosten", Rechnung/Konto.

**159-Zins-Beobachtung (seit 09.11.):** Browser-Check heute: **weiterhin „Zinssatz: ab 3,00 % effektivem Jahreszins"** — unverändert zum 16.11./23.11. (09.11.: 3,19 %). Statischer Abruf zeigt weiterhin den Platzhalter „ab -,-- %" (client-seitig gerendert). Kein Content-Bezug: Kein Artikel nennt einen konkreten KfW-Zins.

**Link-Status:** 242/254 distinct URLs HTTP 200 (`research/check_foerder_links_301126.py`, Log; Scope 41 Artikel). Die 12 Fails, je 1 Retry geprüft (`research/classify_link_fails_301126.py` + `probe_drv_301126.py`): **bundesgerichtshof.de ×3 (403 ganze Domain inkl. Homepage = Bot-Wall — neu im Scope über den WEG-Artikel `treppenlift-eigentumswohnung-weg`)**, **pflege.net ×3 (403 ganze Domain, Klassifikation unverändert)**, **recht.bund.de ×2 (403 ganze Domain)**, **rehadat-gkv.de ×2 (503 ganze Domain)** — alles kein Link-Rot, Links bleiben mit altem checked_at. DRV (000 → s. o. Fix) und **fliesenwerker.de (im Batch 000/Fail, direkter Re-Probe 200 = transient)** behoben. Artikel #41 (`treppenlift-eigentumswohnung-weg`, seit 23.11. neu): **0 neue Förder-Claims** (nur WEG-Recht/BGH) — Assertionssatz unverändert korrekt.

**Geänderte Dateien:** 20 × `content-ready/*.json` — 38 `checked_at` → 2026-11-30 (Scope: §40, §35a, 455-B, 159, BMG, NRW.BANK, StMB, DRV-reha; **bewusst nicht** hochgesetzt: §554/§20 WEG/BGB/GKV-PDFs/BGH/pflege.net/rehadat (heute nur Link-Status bzw. WAF-Klassifikation), Gesamtdisclaimer „2. November" in wohnumfeldverbesserung, historische Datumsaussagen) + DRV-URL → www-Form ×1 + 9 sichtbare KfW-Prüfdatumsangaben → „30. November 2026" (bad-umbau ×2, bodengleiche ×2, wanne ×1, money-page ×3 + „Status am 30.11.2026" ×1; alle durch heutigen curl+Browser-Check gedeckt). `data/content.json` unangetastet (Altentwürfe, Renderer überschreibt).

**Build/Deploy:** build:launch (62 Seiten, Mode: LAUNCH index) + test_site.py (68 HTML, Sitemap 60 locs) + test_articles.py (41 Artikel) + test_partner_links.py PASS; `npm test` exit 0. Dist-Readback: money-page 4× „30. November 2026" + „Status am 30.11.2026" ×1 + 0× 23-November; bad-umbau/bodengleiche je 3× (2 Prosa + 1 JSON-LD-Spiegel), wanne 1×, je 0× Rest; DRV www-Form gerendert, 0× Nicht-www; 20 Dateien mit „geprüft 2026-11-30"-Footer. Commit `cf1c850` gepusht (47 Dateien: 20 content-ready + 27 research; Parallel-Run-dist-Churn unberührt), CI-Run 46374003941 **success** (voller-SHA-Wait über wait_ci_foerder_091126.py). **Live-Readback** (`research/live_readback_301126.py`, Log `live_readback_301126.log`): **22/22 PASS**, Deploy nach 1 Poll live — money-page „30. November 2026" ≥3 + „Status am 30.11.2026" ×1 + 0× 23-November + geprüft-2026-11-30 ×6 (§554 bleibt alt) + Ampel 220.000/10.000 + 455-B-Verbatim; bad-umbau/bodengleiche/wanne je neues Datum, 0× 23-November, geprüft-2026-11-30 ×4; ohne-pflegegrad DRV www-URL ×1 + 0× Nicht-www + geprüft-2026-11-30 ×1 + Restquellen 11-11 ×27; robots aller Seiten `index,follow`, Homepage `index,follow`.

---

## Prüflauf 23.11.2026, 08:20–08:55 CET (cron, autonomous)

**Ergebnis in einem Satz:** Alle förderrelevanten Zahlen und Rechtsaussagen des Live-Contents stimmen zum Quellenstand vom 23.11.2026 — **null sachliche Abweichungen** (47 curl-Volltext-Assertionen PASS, Browser-Check 11/11 sichtbar/im DOM, Link-Check 234/241 HTTP 200 — 7 Fails, davon 6 Bot-Wall/503 und 1 echtes Link-Rot → **1 Quellen-Swap als einziger Content-Fix**). Geändert wurden: VZ-Zitatquelle, 38 × `checked_at` → 2026-11-23 (nur heute re-verifizierte Quellen), 9 sichtbare KfW-Abrufdaten „16./18. → 23. November 2026".

**Prüffläche erweitert (neu seit dem 16.11.-Lauf):** Die Money-Page `treppenlift-zuschuss` (Blitz-SEO-Refresh 18.11.) trägt jetzt die **4-Wege-Ampel-Tabelle** (§40 Pflegekasse / 455-B gestoppt / 159 Kredit / Landesprogramme) samt 455-B-Wortlaut-Verbatim „Diesen Zuschuss können Sie nicht mehr beantragen" und den Landes-Claims **NRW.Bank „Zinsgünstige Darlehen bis 220.000 €"** sowie **StMB „leistungsfreies Baudarlehen von bis zu 10.000 Euro"** — heute alle im Original **verbatim PASS**. Zusätzlich `badumbau-kosten` (39. Ratgeber, 17.11.): § 35a EStG-Block („um 20 Prozent … höchstens jedoch um 1 200 Euro", „gilt nur für Arbeitskosten", Rechnung/Konto, Abs. 3 Satz 2 verbatim „Dies gilt nicht für öffentlich geförderte Maßnahmen, für die zinsverbilligte Darlehen oder steuerfreie Zuschüsse in Anspruch genommen werden") — heute **5/5 PASS** gegen den frischen Gesetzentext. `hausnotruf-fuer-paare`/`-smartwatch`: 0× Förderbeträge, nichts zu prüfen. Das „Stand: Oktober 2026" in badumbau-kosten ist der **Quellen-eigene Stand** von konstruktionsfuhrer.de (historische Attribution) — korrekt nicht angetastet.

**Verifiziert am 23.11.2026 (Belege `research/evidence/foerder-231126-*.html`, Skript `research/verify_foerder_231126.py`, Log `verify_foerder_231126.log`):**
- **§ 40 SGB XI** (gesetze-im-internet, ISO-8859-1): 15/15 PASS — Abs. 2 „42 Euro" ✓, Abs. 3 „zehn vom Hundert, höchstens jedoch 25 Euro je Pflegehilfsmittel" ✓, Abs. 4 „subsidiär"/Zweckformel/„4 180 Euro je Maßnahme"/Ganzsatz-verbatim/„16 720 Euro"/anteilig ✓, Abs. 7 „drei Wochen"/„fünf Wochen"/„als genehmigt" ✓, Fußnote „ab dem 1.1.2025" ✓ — unverändert.
- **KfW 455-B**: 7/7 PASS (curl) + 6/6 im Browser sichtbar — Antragstopp inkl. Money-Page-Verbatim, „ausgeschöpft", „Laufende Anträge nicht betroffen", „reserviert", 2027 (bedingt), „noch nicht mit Ihrem Vorhaben begonnen". **Kein Neustart-Hinweis**: „2026" 0× im Fließtext (nur Evidence-Interne), „Sobald uns weitere Informationen vorliegen…" unverändert. Canonical = zitierte Umlaut-Form.
- **KfW 159**: 9/9 PASS (curl) + 5/5 Browser (2 sichtbar, 3 Akkordeon/DOM) — 50.000 €/WE, Haushaltsvorbehalt, kein Rechtsanspruch, Fachunternehmen, vor Vertragsabschluss, Treppenlifte, Kombinations-Ausschluss, Nachfinanzierungs-Ausschluss. Canonical = zitierte Umlaut+Slash-Form.
- **BMG Zuschüsse Wohnungsanpassung**: 4/4 PASS + 2.090 € Wohngemeinschaft ✓ + **Zinspassage unverändert**: „…zinsvergünstigte Kredite ab 2,19 Prozent (Stand: 10. Juli 2025) bis zu einer Höhe von 50.000 Euro…" → Artikel-Zitat `hilfsmittel-dusch-wc` bleibt exakt korrekt.
- **NRW.BANK** (Eigentumsförderung – Modernisierung): „Zinsgünstige Darlehen bis 220.000 €" verbatim ✓ (Money-Page-Claim „zinsgünstige Darlehen bis 220.000 Euro" deckungsgleich).
- **StMB Bayern**: „leistungsfreien Baudarlehen von bis zu 10.000 Euro" verbatim ✓ + Einkommensgrenzen-/Mittel-Vorbehalt auf der Quellseite sichtbar (Money-Page-Zeile bleibt ehrlich generisch: „eigene Voraussetzungen, Zuständigkeiten und Antragswege").
- **§ 35a EStG**: 5/5 PASS (siehe oben).

**159-Zins-Beobachtung (seit 09.11.):** Browser-Check heute: **weiterhin „Zinssatz: ab 3,00 % effektivem Jahreszins"** — unverändert zum 16.11. (09.11.: 3,19 %). Statischer Abruf zeigt weiterhin den Platzhalter „ab -,-- %" (client-seitig gerendert). Kein Content-Bezug: Kein Artikel nennt einen konkreten KfW-Zins (Ex-post-Grep bleibt leer); keine Korrektur, kein Pflicht-Add-on.

**Link-Rot-Fix (der einzige Content-Fix heute):** `hausnotruf-angehoerige-einrichten` [7] zitierte die **VZ-Veranstaltungsseite** „Für den Ernstfall gewappnet…" — nach Event-Ende jetzt **404** (Wayback-Snapshot 09.11.2026: 200 + das Verbatim-Zitat dort belegt; Evidence `foerder-231126-vz-alt-wayback.html`). Ersatz: durable VZ-Wissenseite **`/vorsorgevollmacht`** (Abruf heute 200, „Stand: 21. September 2026"; Evidence `foerder-231126-vz-vorsorgevollmacht.html`) — dieselbe Aussage wörtlich vorhanden: „Viele glauben, dass Ehepartner:innen oder Kinder im Not- oder Krankheitsfall Entscheidungen für den anderen fällen können. Das aber geht nur mit einer ausdrücklichen Vollmacht." Die beiden Artikel-Flüsterzitate wurden deshalb in Paraphrasen ohne Anführungszeichen überführt (nichts behauptet mehr wörtliche Unterstützung einer toten Seite); Source-Title/URL/checked_at → heute. Skript `research/fix_vz_and_bump_231126.py` (atomar, Zähler-Assertions), 20 content-ready-Dateien, Diff-Sanity: 52/52 Plus-Zeilen ausschließlich Datum-/VZ-Kontext.

**Link-Status:** 234/241 distinct URLs HTTP 200 (`research/check_foerder_links_231126.py`, Log; Scope jetzt inkl. **nrwbank.de + stmb.bayern.de**). Die 7 Fails, je 1 Retry geprüft: **pflege.net ×3 (403 ganze Domain inkl. Homepage = Bot-Wall, 17.11.-Ledger-Klassifikation unverändert)**, **recht.bund.de (403 ganze Domain = Bot-Wall; PNOG-VO in treppenlift-finanzierung)**, **rehadat-gkv.de ×2 (503 ganze Domain = serverseitig, inkl. Homepage)** — alles kein Link-Rot, Links bleiben mit altem checked_at, Re-Check im Residential-Kontext beim nächsten Lauf. Plus der o. g. echten VZ-404 (behoben).

**Geänderte Dateien:** 20 × `content-ready/*.json` — 38 `checked_at` → 2026-11-23 (Scope: §40, §35a, 455-B, 159, BMG, NRW.BANK, StMB; **bewusst nicht** hochgesetzt: §554 BGB „2026-10-19", GKV-PDFs, pflege.net/rehadat/recht.bund (heute nur WAF/503-Klassifikation), Gesamtdisclaimer „Stand: 2. November 2026" in wohnumfeldverbesserung, BGB-Stichtage „19./20. November 2026" in finanzierung (Rechtsdaten), konstruktionsfuhrer-Eigenstand „Oktober 2026") + 9 sichtbare KfW-Abrufdaten → „23. November 2026" (bad-umbau ×2, bodengleiche ×2, wanne ×1, money-page ×3 + Ampel-Header „Status am 23.11.2026" ×1; alle durch heutigen curl+Browser-Check gedeckt). `data/content.json` unangetastet (Altentwürfe, Renderer überschreibt).

**Build/Deploy:** build:launch (60 Seiten, Mode: LAUNCH index) + test_site.py (65 HTML, Sitemap 53 locs) + test_articles.py (40 Artikel) + test_partner_links.py PASS; `npm test` exit 0. Commit `39c084c` gepusht (40 Dateien: 20 content-ready + 20 research; Parallel-Run-dist-Churn unberührt), CI-Run 45132605115 **success** (voller-SHA-Wait über ci_wait_031126.py). **Live-Readback** (`research/live_readback_231126.log`): **24/24 PASS** — Deploy nach 1 Poll live: money-page „23. November 2026" ×3+ / „Status am 23.11.2026" ×1 / 0× 18-November / geprüft-2026-11-23 ×6 / Ampel 220.000+10.000 unverändert / 455-B-Verbatim ×1; bad-umbau/bodengleiche/wanne je neues Datum ≥ Erwartung, 0× 16-November, geprüft-2026-11-23 ×4; angehoerige neue VZ-URL ×1, tote Event-URL 0×, Paraphrase ohne Alt-Zitat; robots aller Seiten `index,follow`.

**Lesson (Readback-Design):** Der Renderer spiegelt FAQ-Answers ins JSON-LD — jedes Prosa-Datum kann 2× im HTML stehen (bad-umbau live 3× trotz 2× Prosa). Exakte Gleichheits-Assertions gegen Prosa-Zählungen falschen daher; verbindlich sind ≥-Neu- und ==0-Alt-Checks. Die 3 Erstlauf-FAILs waren Readback-Erwartungsfehler, kein Content-Fehler (Ground-Truth: JSON-Quellen + Live-Counts gegengeprüft).

---

## Prüflauf 16.11.2026, 08:20–08:41 CET (cron, autonomous)

**Ergebnis in einem Satz:** Alle förderrelevanten Zahlen und Rechtsaussagen des Live-Contents stimmen zum Quellenstand vom 16.11.2026 — **null Abweichungen, keine sachliche Korrektur nötig** (34 curl-Volltext-Assertionen PASS, Browser-Check 455-B 6/6 sichtbar, 79/79 offizielle URLs HTTP 200 — 8 davon nach jeweils einem Retry, transienter gesetze-im-internet Rate-Limit). Geändert wurden nur Prüfdaten.

**Kernbeobachtung heute (Zinssatz-Volatilität bestätigt):** Die KfW-159-Seite rendert im Browser jetzt **„Zinssatz: ab 3,00 % effektivem Jahreszins"** — 09.11. noch 3,19 %, statischer Abruf zeigt weiterhin den Platzhalter „ab -,-- %" (3,19/3,00/2,35/2,19: kein Treffer im statischen HTML). Innerhalb einer Woche −0,19 pp → der Zins ist dynamisch und ohne Ankündigung änderbar. **Ex post bestätigt: Der Content nennt nirgends einen konkreten KfW-Zins** (grep 3,00/3,19 in content-ready: 0 Treffer). Die Behauptung des neuen Artikels `treppenlift-finanzierung` („die KfW-Seite rendert heute höhere Sätze [als das kursierende 2,35 %]-Echo") bleibt mit 3,00 % **wahr** und wurde heute im Browser belegt; „2,35" taucht auf der KfW-Seite nicht auf (PASS-Abwesenheit).

**Prüffläche erweitert (neue Artikel seit 09.11.):** `treppenlift-finanzierung` zitiert § 40 Abs. 4 als Ganzsatz („Die Zuschüsse dürfen einen Betrag in Höhe von 4 180 Euro je Maßnahme nicht übersteigen." [20]) — heute **verbatim im Gesetzestext PASS** (15. §40-Assertion). Die Artikel 23/24 (ohne-pflegegrad, entlassung) haben KfW-/Betrags-Bezüge bewusst 0× — nichts zu prüfen.

**Verifiziert am 16.11.2026 (Belege `research/evidence/foerder-161126-*.html`, Skript `research/verify_foerder_161126.py`, Log `verify_foerder_161126.log`):**
- **§ 40 SGB XI** (gesetze-im-internet, ISO-8859-1): 15/15 PASS — Abs. 2 „42 Euro" ✓, Abs. 3 „zehn vom Hundert, höchstens jedoch 25 Euro" ✓, Abs. 4 „subsidiär"/Zweckformel/„4 180 Euro je Maßnahme"/Ganzsatz-verbatim/„16 720 Euro"/anteilig ✓, Abs. 7 „drei Wochen"/„fünf Wochen"/„als genehmigt" ✓, Fußnote „ab dem 1.1.2025" ✓ — unverändert zu 09.11.
- **KfW 455-B**: 6/6 PASS (curl) + 6/6 im Browser sichtbar — Antragstopp-Wortlaut, ausgeschöpft, „Laufende Anträge nicht betroffen", „reserviert", 2027-Neu-Bundesmittel (bedingt), „noch nicht mit Ihrem Vorhaben begonnen" — **kein Neustart-Hinweis**: einziger „2026"-Treffer = Copyright-Footer (curl+Browser), „Neustart" 0×. Verweist weiterhin auf 159 als Alternative.
- **KfW 159**: 9/9 PASS (curl) + Kernsätze im Browser sichtbar (50.000/WE, Haushaltsvorbehalt, Kombinations-FAQ inkl. DOM-Fallback) — unverändert; canonical = zitierte Form (Umlaut+Slash).
- **BMG Zuschüsse zur Wohnungsanpassung**: 4/4 PASS (4.180/16.720 €, PG 1–5, Zweitzuschuss) + 2.090 €/Person Wohngemeinschaft ✓ + **Zinspassage unverändert**: „zinsvergünstigte Kredite ab 2,19 Prozent (Stand: 10. Juli 2025)" weiterhin auf der BMG-Seite → Artikel-Zitat `hilfsmittel-dusch-wc` bleibt exakt korrekt (offener Punkt aus 26.10. bleibt geschlossen).

**Browser-Check (Chromium, Log `research/browser_check_foerder_161126.log`):** 159: Zins-Kontext „Zinssatz: ab 3,00 %Zinsbeispiel…" im textContent, „2,35" abwesend ✓, Platzhalter nach JS-Render ersetzt ✓, 50.000/Haushaltsvorbehalt/Kombinations-FAQ sichtbar ✓. 455-B: 6/6 Stopp-Sätze sichtbar ✓. Hinweis: KfW-Cookie-Banner lag über dem Viewport (Screenshots zeigen Banner, textContent-Extraktion davon unabhängig — Needles im DOM).

**Link-Status:** 79/79 distinct offizielle URLs HTTP 200 (`research/check_foerder_links_161126.py`, Log) — Prüffläche automatisch gewachsen (neue Artikel: BGB §491–§502/§312g/§356b, SGB IX §§6/47/77/90/99/104/113/117, SGG, UWG, GKV-PDFs). 8 URLs (gesetze-im-internet) antworteten im ersten Lauf mit 000 (Rate-Limit), je **ein Retry = 200** — transient, kein Link-Rot (Lesson aus 26.10.-Lauf befolgt).

**Geänderte Dateien:** 17 × `content-ready/*.json` — **32 `checked_at` → 2026-11-16** (nur heute re-verifizierte Quellen §40/455-B/159/BMG-wohnanp; Skript `research/bump_checked_at_161126.py`, URL-Zeilen-Zustandsautomat, Diff-Sanity 0 Fremdzeilen) + **7 sichtbare KfW-Prüfdatumsangaben** „9. → 16. November 2026" (bad-umbau ×2, bodengleiche ×2, treppenlift-zuschuss ×2 — inkl. „direkt im Browser geprüft" —, wanne ×1; gedeckt durch heutigen curl+Browser-Check). Bewusst **nicht** hochgesetzt: Gesamtdisclaimer „2. November" (wohnumfeldverbesserung), BGB/Reform-Stichtage „19./20. November 2026" (finanzierung/ohne-pflegegrad — Rechtsdaten, keine Prüfdaten), historische Herstellerangaben. `data/content.json` unangetastet (Altentwürfe, Renderer überschreibt).

**Build/Deploy:** build:launch (57 Seiten, Mode: LAUNCH index) + test_site.py + test_articles.py + test_partner_links.py PASS. Dist-Readback: 4 Artikel mit „16. November 2026", 17 Seiten mit „2026-11-16"-Footer; einziger verbleibender „9. November"-Treffer im dist = BGB-Stichtag „**19**. November 2026" (Substr-Treffer, korrekt unverändert). Commit `e3f515b` gepusht (28 Dateien: 17 content-ready + 11 research), CI-Run 43824372938 **success**, Live-Readback (`research/live_readback_161126.py`, Log): **8/8 ALL PASS** — 4 KfW-Artikel „16. November 2026" (zuschuss 3×/„9. November" 0× + „geprüft 2026-11-16"), wohnumfeldverbesserung Gesamtdisclaimer „2. November" unverändert 1× (korrekt), hilfsmittel-dusch-wc BMG-Zinspassage 1×, finanzierung BGB-Stichtag „19. November" 1× + „geprüft 2026-11-16", alle robots `index,follow`, Homepage `index,follow`.

---

## Prüflauf 09.11.2026, 08:20–08:52 CET (cron, autonomous)

**Ergebnis in einem Satz:** Alle förderrelevanten Zahlen und Rechtsaussagen des Live-Contents stimmen zum Quellenstand vom 09.11.2026 — **null Abweichungen** (33 curl-Volltext-Assertionen PASS, Browser-Check 11/11 PASS, 37/37 offizielle URLs HTTP 200). KfW-455-B-Antragstopp unverändert; KfW-159-Bedingungen unverändert; BMG-Werte inkl. Zinspassage unverändert.

**Neue Beobachtung (kein Korrekturanlass, ledger-notiert):** Die **KfW-159-Seite zeigt gerendert erstmals einen eigenen Zinssatz: „Zinssatz: ab 3,19 % effektivem Jahreszins"** (statischer HTML-Extrakt zeigt weiterhin den Platzhalter „ab -,-- %" — der Satz wird client-seitig gerendert; Browser-Check via Chromium 09.11. belegt die 3,19 %). Kein Content-Bezug: Kein Artikel behauptet etwas über den KfW-159-Zinssatz; der einzige konkrete Zins im Live-Content ist das korrekt dem **BMG** zugeschriebene Zitat „ab 2,19 Prozent (Stand: 10. Juli 2025)" (`hilfsmittel-dusch-wc-uebernahme`, Quelle [7]) — die BMG-Seite enthält die Aussage weiterhin (09.11. PASS), das Zitat bleibt exakt korrekt. „Zinsverbilligt"-Formulierungen in bodengleiche/steuerlich-absetzen bleiben wahr. Beim nächsten Lauf: prüfen, ob die 3,19 % auch im statischen Abruf erscheinen und ob sich ein 159-Zins-Hinweis für einen der KfW-Artikel anbietet (keine Pflicht — keine falsche Aussage im Content).

**Verifiziert am 09.11.2026 (Belege `research/evidence/foerder-091126-*.html`, Skript `research/verify_foerder_091126.py`, Log `verify_foerder_091126.log`):**
- **§ 40 SGB XI** (gesetze-im-internet, ISO-8859-1): 14/14 PASS — Abs. 2 „42 Euro" ✓, Abs. 3 „zehn vom Hundert, höchstens jedoch 25 Euro" ✓, Abs. 4 „subsidiär"/Zweckformel/„4 180 Euro je Maßnahme"/„16 720 Euro"/anteilig ✓, Abs. 7 „drei Wochen"/„fünf Wochen"/„als genehmigt" ✓, Fußnote „ab dem 1.1.2025" ✓ — unverändert zu 02.11.
- **KfW 455-B**: 6/6 PASS — Antragstopp („können Sie nicht mehr beantragen", „ausgeschöpft"), „Laufende Anträge nicht betroffen", Zusage „reserviert", 2027 nur bei neuen Bundesmitteln, „noch nicht mit Ihrem Vorhaben begonnen" — unverändert. Canonical = exakt die zitierte Form (Umlaut).
- **KfW 159**: 9/9 PASS auf der Kanonikalform (Umlaut+Slash) — 50.000 €/WE, Haushaltsmittelvorbehalt, kein Rechtsanspruch, Fachunternehmen, vor Vertragsabschluss, Treppenlifte (FB 3), Kombinationsausschluss, Nachfinanzierungs-Ausschluss — unverändert. Canonical = zitierte Form.
- **BMG Zuschüsse zur Wohnungsanpassung**: 4/4 PASS (4.180/16.720 €, PG 1–5, Zweitzuschuss) + 2.090 €/Person Wohngemeinschaft ✓ + Zinspassage „ab 2,19 Prozent (Stand: 10. Juli 2025)" unverändert ✓.

**Browser-Check (Chromium, `research/browser_check_foerder_091126.mjs`, Log `browser_check_foerder_091126.log`):** 455-B 6/6 sichtbar; 159 Kanonikalform 5/5 (2 sichtbar, 3 FAQ-Needles nur im DOM — bekanntes Akkordeon-Verhalten, textContent-Fallback greift).

**Link-Status:** 37/37 im Content zitierte offizielle URLs HTTP 200 (`research/check_foerder_links_091126.py`, Log `check_foerder_links_091126.log`) — inkl. der neuen Artikel (hausnotruf-mobil, wohnumfeldverbesserung, GKV-PDF).

**Geänderte Dateien:** 16 × `content-ready/*.json` — **31 `checked_at` → 2026-11-09** (nur heute re-verifizierte Quellen § 40/455-B/159/BMG; Skript `research/bump_checked_at_091126.py`, Zeilen-Zustandsautomat, Marker decken Umlaut- UND encodierte Formen) + **7 sichtbare KfW-Prüfdatumsangaben** „2. November" → „9. November 2026" (bad-umbau ×2, bodengleiche ×2, treppenlift-zuschuss ×2 — inkl. „direkt im Browser geprüft" —, wanne ×1; durch heutigen curl + Browser-Check 11/11 gedeckt). Bewusst **nicht** hochgesetzt: Gesamtdisclaimer „Stand: 2. November 2026" in wohnumfeldverbesserung (umfasst AOK/DAK/Kassenformular/pflege.de — heute nur per Link-Status geprüft, kein Überclaiming) und alle übrigen Quellenprüfdaten. `data/content.json` unangetastet (Altentwürfe, Renderer überschreibt).

**Build/Deploy:** build:launch (50 Seiten, Mode: LAUNCH index) + test_site.py + test_articles.py + test_partner_links.py PASS. Commit `1279a39` gepusht (28 Dateien: 16 content-ready + 12 research; Parallel-Run-Churn unberührt), CI-Run 42579543595 **success**.

**Live-Readback (09.11., öffentliche URL `research/live_readback_091126.py`, Log `live_readback_091126.log`):** 7/7 ALL PASS — treppenlift-zuschuss „9. November 2026" 3×/„2. November" 0× + „geprüft 2026-11-09"-Footer; bad-umbau 3×/0×; bodengleiche 3×/0×; wanne 1×/0×; wohnumfeldverbesserung Gesamtdisclaimer „2. November" unverändert 1× (korrekt); hilfsmittel-dusch-wc BMG-Zinspassage 1×; alle Seiten robots `index,follow`, HTTP 200; Homepage `index,follow`.

**Lessons:** (1) `gh run list --json status` liefert **lowercase** Werte (`"completed"`, `"in_progress"`) — Case-sensitiver Vergleich auf `'COMPLETED'` lässt den Wait-Loop endlos laufen (Beweis kam trotzdem aus dem Log; Skript künftighin case-insensitive). (2) Cron-Sicherheitsfilter blockt inline `python3 -c` als „dangerous script execution" — URL-Kodierung/Checks immer als Skriptdatei ablegen. (3) `git add` mit einer nicht existierenden pathspec bricht VOR dem Staging ab (atomar) — gestagte Menge danach kurz verifizieren.

---

## Prüflauf 02.11.2026, 08:12–08:45 CET (cron, autonomous)

**Ergebnis in einem Satz:** Alle förderrelevanten Zahlen und Rechtsaussagen des Live-Contents stimmen zum Quellenstand vom 02.11.2026 — **null Abweichungen** (42 Volltext-Assertionen PASS per curl). Der offene Beobachtungspunkt vom 01.11. ist **geschlossen und umgesetzt**: KfW kanonikalisiert 159 auf Umlaut + trailing slash; die zitierten KfW-URLs wurden darauf normalisiert (kosmetischer Zitier-Fix, kein Inhaltsfehler — beide Formen inhaltlich identisch). BMG nennt weiterhin „ab 2,19 Prozent (Stand: 10. Juli 2025)“ (Artikel-Attribution korrekt); KfW 159 zeigt weiter keinen eigenen Satz („ab -,-- %“).

**Kanonikalbefund (offener Punkt 01.11.):** KfW 159 antwortet auf **beide** bisher zitierten Formen (encodiert + Umlaut, ohne Slash) mit **301** → Umleitung über einen **http-Zwischenschritt** auf die trailing-slash-Form (2 Hops). `<link rel="canonical">` + `og:url` der Zielseite: `…/Bestehende-Immobilie/Förderprodukte/Altersgerecht-Umbauen-(159)/` (Umlaut + Slash). 455-B: die zitierte encodiert-Form antwortet direkt 200 (kein Redirect), canonical ist ebenfalls die Umlaut+Slash-Form. → **Fix:** 8 Zitier-URLs in 4 Artikeln auf die Kanonikalform normalisiert (455-B `%C3%B6`→`ö` 4×; 159 → Umlaut+Slash 4×, davon 1× encodiert). Identischer Assertionssatz 9/9 auf alter und neuer Form (`curl -L`); Leser sparen künftig die Redirect-Kette. Keine sonstigen Referenzen auf die Altformen in tests/data/scripts.

**Verifiziert am 02.11.2026 (Volltext-Assertionen, Belege `research/evidence/foerder-021126-*.html`, Skript `research/verify_foerder_021126.py`, Log `verify_foerder_021126.log`):**
- **§ 40 SGB XI** (gesetze-im-internet, ISO-8859-1): 14/14 PASS — Abs. 2 „42 Euro“ ✓, Abs. 3 „zehn vom Hundert, höchstens jedoch 25 Euro je Pflegehilfsmittel“ ✓, Abs. 4 „subsidiär“/Zweckformel/„4 180 Euro je Maßnahme“/„16 720 Euro“/anteilige Aufteilung ✓, Abs. 7 „drei Wochen“/„fünf Wochen“/„als genehmigt“ ✓, Fußnote „ab dem 1.1.2025“ ✓ — unverändert zu 01.11.
- **KfW 455-B**: 6/6 PASS — Antragstopp („können Sie nicht mehr beantragen“, „ausgeschöpft“), „Laufende Anträge nicht betroffen“, Zusage „reserviert“, 2027 nur bei neuen Bundesmitteln, „noch nicht mit Ihrem Vorhaben begonnen“ — unverändert.
- **KfW 159**: 9/9 PASS auf **beiden** URL-Varianten (vor der Normalisierung gezogen) — 50.000 €/WE, Haushaltsmittelvorbehalt, kein Rechtsanspruch, Fachunternehmen, vor Vertragsabschluss, Treppenlifte (FB 3), Kombinationsausschluss, Nachfinanzierungs-Ausschluss — unverändert.
- **BMG Zuschüsse zur Wohnungsanpassung**: 4/4 PASS (4.180/16.720 €, PG 1–5, Zweitzuschuss) + 2.090 €/Person Wohngemeinschaft ✓ + **Zinspassage unverändert**: „…zinsvergünstigte Kredite ab 2,19 Prozent (Stand: 10. Juli 2025) bis zu einer Höhe von 50.000 Euro…“ → Artikel `hilfsmittel-dusch-wc-uebernahme` zitiert das korrekt dem BMG zu; keine Änderung nötig.

**Browser-Check (Chromium, `research/browser_check_foerder_021126.mjs`, Log `browser_check_foerder_021126.log`):** 455-B **6/6 sichtbar**; 159 auf der **neuen Kanonikalform** 5/5 — davon 2 sichtbar, 3 FAQ-Needles **nur im DOM** (eingeklappte Akkordeons). **Lesson:** `document.body.innerText` enthält eingeklappte Akkordeon-Inhalte nicht — Browser-Checks für FAQ-/Förderbereich-Needles brauchen einen `textContent`-Fallback (Skript hat beides, Layer wird je Needle ausgegeben).

**Geänderte Dateien:** 14 × `content-ready/*.json` (28 `checked_at` → 2026-11-02, Skript `research/bump_checked_at_021126.py`) + 8 KfW-Zitier-URLs → Kanonikalform (4 Artikel) + **7 sichtbare KfW-Prüfdatumsangaben** „1. November“ → „2. November 2026“ (bad-umbau ×2, bodengleiche ×2, treppenlift-zuschuss ×2 — inkl. „direkt im Browser geprüft“ —, wanne ×1; gedeckt durch den heutigen Browser-Check 11/11). Diff-Sanity: 43/43 geänderte Zeilen ausschließlich `checked_at`/kfw.de/„November 2026“, 0 Fremdzeilen. Bewusst **nicht** hochgesetzt: Gesamtdisclaimer „Abrufstand 19.10./16.10.“ (hilfsmittel-pflegekasse, rollator, pflegegrad, verhinderungspflege — deren übrige Quellen heute nicht inhaltlich neu geprüft) und historische Datumsaussagen. `data/content.json` unangetastet (Altentwürfe, Renderer überschreibt).

**Build/Deploy:** build:launch (45 Seiten, Mode: LAUNCH index) + test_site.py + test_articles.py + test_partner_links.py PASS. Commit `c916862` gepusht (nur eigene Dateien, Parallel-Run-dist-Churn unberührt), CI-Run 41404999468 **success**. Hinweis: die Mode-Angabe in der Summary-Zeile von test_site.py hängt am `INDEX`-Env-Var-Default (druckt „PREVIEW“, auch wenn LAUNCH gebaut wurde) — die verbindlichen Robots-Assertions pro Datei sind es, die greifen.

**Live-Readback (02.11., öffentliche URL):** `treppenlift-zuschuss` zeigt „2. November 2026 direkt im Browser geprüft“ + beide KfW-Links in Kanonikalform (159 Umlaut+Slash als href, 455-B Umlaut), **0** verbleibende encodiert-Formen, robots `index,follow`; bad-umbau / bodengleiche / wanne je HTTP 200 mit 2.-November-Datum, Kanonikal-URLs und 0 encodiert-Resten; Homepage `index,follow`.

---

## Prüflauf 01.11.2026, 21:16–21:30 CET (cron, autonomous)

**Ergebnis in einem Satz:** Alle förderrelevanten Zahlen und Rechtsaussagen des Live-Contents stimmen zum Quellenstand vom 01.11.2026 — **null Abweichungen** (47 Content-Assertionen PASS). Der offene Beobachtungspunkt vom 26.10. ist **geschlossen**: BMG nennt weiterhin „ab 2,19 Prozent (Stand: 10. Juli 2025)" unverändert; das Artikelzitat bleibt exakt korrekt. KfW 159 zeigt weiter keinen eigenen Satz („ab -,-- %").

**Verifiziert am 01.11.2026 (Volltext-Assertionen, Belege `research/evidence/foerder-011126-*.html`, Skript `research/verify_foerder_011126.py`):**
- **§ 40 SGB XI** (gesetze-im-internet, ISO-8859-1): 14/14 PASS — Abs. 2 „42 Euro" ✓, Abs. 3 „zehn vom Hundert, höchstens jedoch 25 Euro je Pflegehilfsmittel" ✓, Abs. 4 „subsidiär"/Zweckformel/„4 180 Euro je Maßnahme"/„16 720 Euro"/anteilige Aufteilung ✓, Abs. 7 „drei Wochen"/„fünf Wochen"/„als genehmigt" ✓, Fußnote Betragsstand „ab dem 1.1.2025" ✓ — alles unverändert zu 26.10.
- **KfW 455-B**: 6/6 PASS — Antragstopp („können Sie nicht mehr beantragen", „ausgeschöpft"), „Laufende Anträge nicht betroffen", Zusage „reserviert", 2027 nur bei neuen Bundesmitteln, „noch nicht mit Ihrem Vorhaben begonnen" — unverändert.
- **KfW 159**: 9/9 PASS **auf beiden URL-Varianten** (encodiert + Umlaut) — „bis zu 50.000 Euro je Wohneinheit", Haushaltsmittelvorbehalt/kein Rechtsanspruch, „Fachunternehmen", „vor dem Abschluss", „Treppenlifte", FAQ „Kombination der Förderungen für die gleiche Maßnahme ist nicht möglich", „Nachfinanzierung" — unverändert. KfW zeigt weiter „ab -,-- %" (kein eigener Zinssatz publiziert).
- **BMG Zuschüsse zur Wohnungsanpassung**: 4/4 PASS („bis zu 4.180 Euro", „Pflegegrade 1 bis 5", „16.720 Euro", Zweitzuschuss „zweites Mal") + 2.090 €/Person Wohngemeinschaft ✓ + **Zinspassage unverändert**: „…zinsvergünstigte Kredite ab 2,19 Prozent (Stand: 10. Juli 2025) bis zu einer Höhe von 50.000 Euro…" → Artikel `hilfsmittel-dusch-wc-uebernahme` zitiert das korrekt dem BMG zu (Quelle [7]); keine Änderung nötig.

**Link-Status:** 29/30 distinct offizielle URLs HTTP 200 (`research/check_foerder_links_011126.py`). Der eine „FAIL" war ein Artefakt des Prüfskripts (urllib verweigert Umlaut-Pfade ohne Prozentkodierung; via curl bestätigt: beide 159-Varianten antworten nach Redirect-Kette mit identischem Inhalt — beide Varianten bestehen denselben 9er-Assertionssatz). Skript gepatcht (`urllib.parse.quote`).

**Neue Beobachtung (kein Korrekturanlass):** KfW-159 antwortet jetzt mit **301** auf die zitierten URLs (Ziel: trailing-slash-Variante `…Altersgerecht-Umbauen-(159)/`). Für Browser-Besucher folgen die zitierten Links korrekt auf; Belegdateien mit `curl -L` gezogen. Beim nächsten Lauf prüfen, ob KfW die trailing-slash-Form als Kanonikalusgabe macht (dann ggf. zitierte URLs auf die Endform stellen — rein kosmetisch, kein Inhaltsfehler).

**Geänderte Dateien:** 14 × `content-ready/*.json` (28 `checked_at` → 2026-11-01, Skript `research/bump_checked_at_011126.py`, Zeilen-Zustandsautomat statt JSON-Roundtrip; Diff-Sanity: nur Datumszeilen) + **7 sichtbare KfW-Prüfdatumsangaben** „26. Oktober" → „1. November 2026" (treppenlift-zuschuss: Fließtext „direkt im Browser geprüft" — zusätzlich durch heutigen Playwright-Browser-Check 6/6 PASS gegen die Live-KfW-Seite gedeckt — und FAQ; bad-umbau: Fließtext + FAQ; wanne-zur-dusche: Fließtext; bodengleiche: Fließtext + FAQ). Erster Grep fand nur 3 der 7 (length-anchored Regex `.{60}Oktober` versagte bei kürzeren Passagen) — zweiter unanchored Sweep fand die restlichen 4; Lesson: Datums-Sweeps immer unanchored. Bewusst **nicht** hochgesetzt: Gesamtdisclaimer „Abrufstand vom 19.10./16.10." (hilfsmittel-pflegekasse, rollator, pflegegrad, verhinderungspflege — deren Quellensets heute nur per Link-Status, nicht inhaltlich neu geprüft) und historische Datumsaussagen (TK-Preise 14.10., VZ-Verbandsklage 8.10., Editorial-Check-Angaben 23.10./26.10. in angebote-vergleichen/schmale-treppe/steuerlich-absetzen — deren Quellensets heute nicht neu geprüft wurden, die Sätze sind historisch wahr). `data/content.json` unangetastet (Altentwürfe, werden vom Renderer überschrieben).

---

## Prüflauf 26.10.2026, 08:01–08:35 CET (cron, autonomous)

**Ergebnis in einem Satz:** Alle förderrelevanten Zahlen und Rechtsaussagen des Live-Contents stimmen zum Quellenstand vom 26.10.2026 — **null Abweichungen**, keine sachlichen Korrekturen nötig. Aktualisiert wurden nur Prüfdaten (`checked_at` → 2026-10-26) für die heute tatsächlich neu verifizierten Quellen sowie 8 sichtbare KfW-Prüfdatumsangaben („19. Oktober"→„26. Oktober") in 4 Artikeln.

**Verifiziert am 26.10.2026 (Volltext-Assertionen, Belege `research/evidence/foerder-261026-*.html`):**
- **§ 40 SGB XI** (gesetze-im-internet, ISO-8859-1): Abs. 2 „42 Euro"/Kostenerstattung ✓, Abs. 3 „zehn vom Hundert, höchstens jedoch 25 Euro je Pflegehilfsmittel" ✓, Abs. 4 „subsidiär" + Zweckformel + „4 180 Euro je Maßnahme" + „16 720 Euro" + „anteilig auf die Versicherungsträger" ✓, Abs. 7 „drei Wochen"/„fünf Wochen"/„als genehmigt" ✓, Fußnote Betragsstand „ab dem 1.1.2025" ✓
- **KfW 455-B**: Antragstopp („können Sie nicht mehr beantragen", „ausgeschöpft") ✓, „Laufende Anträge nicht betroffen" ✓, Zusage = „reserviert" ✓, Wiederöffnung 2027 nur bei neuen Bundesmitteln ✓, „noch nicht mit Ihrem Vorhaben begonnen" ✓ — per curl **und** im echten Chromium (Playwright, gerenderter Text, `research/browser_check_foerder_2610.mjs`, alle 6 PASS)
- **KfW 159**: „bis zu 50.000 Euro je Wohneinheit" ✓, „Vorbehalt verfügbarer Haushaltsmittel" + „Rechtsanspruch … grundsätzlich nicht" ✓, „Fachunternehmen … Eigenleistungen sind nicht förderfähig" ✓, „vor dem Abschluss von Lieferungs- oder Leistungsverträgen" ✓, FAQ „Kombination der Förderungen für die gleiche Maßnahme ist nicht möglich" (sichtbar + JSON-LD) ✓, Ausschluss „Nachfinanzierungen bereits begonnener oder abgeschlossener Vorhaben" ✓, Förderbereich 3 „Treppenlifte …" ✓; beide zitierten URL-Varianten (%C3%B6 und Umlaut) antworten HTTP 200 mit identischem Inhalt
- **BMG Zuschüsse zur Wohnungsanpassung**: „bis zu 4.180 Euro", „Pflegegrade 1 bis 5", „viermal 4.180 … 16.720 Euro", Zweitzuschuss „zweites Mal", 2.090 €/Person Wohngemeinschaft ✓
- **Link-Status aller 28 im Content zitierten offiziellen URLs** (gesetze-im-internet ×19, BMG ×5, KfW ×2+1 Variante): ausnahmslos HTTP 200

**Beobachtung (kein Korrekturanlass):** Die KfW-159-Seite zeigt aktuell „Zinssatz: ab -,-- %" (kein konkreter Satz publiziert). Der Artikel `hilfsmittel-dusch-wc-uebernahme` zitiert „ab 2,19 Prozent (Stand: 10. Juli 2025)" korrekt **dem BMG** zu — BMG-Seite enthält die Aussage weiterhin (26.10. geprüft). Keine Änderung nötig; beim nächsten Lauf prüfen, ob BMG den Stand aktualisiert.

**Lessons (Matching-Technik):** gesetze-im-internet **und** kfw.de rendrieren Soft-Hyphens (U+00AD) in Wörtern („subsid­är", „Haushalts­mittel") — ohne Strippen melden exakte Stringsuchen fälschlich „nicht gefunden" (das Skript `research/verify_foerder_2610.py` stript jetzt U+00AD; erst danach 36/36 Assertionen PASS). Zusätzlich gelernt: Wortlaut-Needles müssen Einschübe wie „des Pflegebedürftigen" berücksichtigen.

**Geänderte Dateien:** 14 × `content-ready/*.json` (28 `checked_at`, 8 Fließtext-/FAQ-/Tabellendaten in bad-umbau-barrierefrei, bodengleiche-dusche-altbau, treppenlift-zuschuss, wanne-zur-dusche). Bewusst **nicht** auf 26.10. gesetzt: „Abrufstand 19.10."-Gesamtdisclaimer in hilfsmittel-pflegekasse, treppenlift-mietwohnung, pflegegrad-caption, verhinderungspflege-caption (deren Quellen sets heute nur per Link-Status, nicht inhaltlich neu geprüft wurden — kein Überclaiming). `data/content.json` unangetastet (Altentwürfe, werden vom Renderer überschrieben).

**Build/Deploy:** build:launch + test_site.py + test_articles.py + test_partner_links.py PASS → Commit gepusht → CI success → Live-Readback öffentliche URL bestätigt (siehe Cron-Report).

---

## Vorheriger Prüflauf

**Prüflauf:** 19.10.2026, 08:02–08:45 CEST (cron, autonomous)
**Umfang:** Alle förder-/rechtsrelevanten Aussagen der 16 Live-Ratgeber (`content-ready/*.json`) gegen heute abgerufene Originale.
**Betroffene Datei `data/content.json` ist bewusst NICHT bearbeitet:** Sie enthält Altentwürfe und wird im Renderer (`generate.mjs` + `article-renderer.mjs`) vollständig durch `content-ready/*.json` überschrieben — Änderungen nur dort wären nicht live.

## Ergebnis in einem Satz

**Keine einzige förderliche Zahl oder Rechtsaussage des Live-Contents weicht vom heutigen Quellenstand ab.** Korrekturgebende Betrags-/Textänderungen waren nicht nötig; aktualisiert wurden nur die sichtbaren Prüfdaten (`checked_at`, „am 14./16. Oktober geprüft"-Sätze) auf 2026-10-19, wo die jeweilige Quelle heute tatsächlich neu abgerufen und jede zitierte Aussage einzeln im Text nachgewiesen wurde.

## Methode

- Abruf per curl der Original-HTML in `research/evidence/foerder-191026-*.html` (Belegdateien, alle HTTP 200).
- gesetze-im-internet.de ist ISO-8859-1 mit HTML-Entities und rendert Tausendergruppen mit geschütztem Leerzeichen (`4 180`); die Auswertung dekodiert Entities, strippt Tags und normalisiert Whitespace, bevor Zahlen asserted werden (naiver `4.180`-Stringsearch meldet fälschlich „nicht gefunden").
- KfW-Seiten: gerenderte Seite (curl) **und** zusätzlich 455-B im echten Browser geprüft (gerenderter Seitentext, Screenshot) — curl und Browser zeigen identischen Status.
- Jede im Live-Content zitierte Kernzahl wurde einzeln im Quelltext lokalisiert (Kontextzitate unten); nicht nur Seite-erreichbar-geprüft.

## Belegte Aussagen je Quelle (Abruf 19.10.2026)

### § 40 SGB XI — gesetze-im-internet.de/sgb_11/__40.html
- **Abs. 2:** Verbrauchshilfsmittel — Aufwendungen der Pflegekassen „dürfen monatlich den Betrag von 42 Euro nicht übersteigen"; Kostenerstattung möglich. (hilfsmittel-Artikel)
- **Abs. 3:** Volljährige zahlen „zehn vom Hundert, höchstens jedoch 25 Euro je Pflegehilfsmittel an die abgebende Stelle"; Härtefall-Befreiung, Belastungsgrenze nach § 62 SGB V. (hilfsmittel, rollator)
- **Abs. 4:** „subsidär" Zuschüsse für individuelle Wohnumfeldverbesserung, Zweckkatalog (häusliche Pflege ermöglichen/erheblich erleichtern, selbständige Lebensführung wiederherstellen), „4 180 Euro je Maßnahme", Mehrpersonen: je 4 180 €, gesamt „16 720 Euro", >4 Berechtigte anteilige Aufteilung. (zuschuss, bad, wanne, mietwohnung, kosten, mieten, tuerbreiten, beleuchtung, hilfsmittel)
- **Abs. 7:** Entscheidung „spätestens bis zum Ablauf von drei Wochen", mit Pflegefachperson/MD „fünf Wochen"; ohne begründete Mitteilung „gilt die Leistung nach Ablauf der Frist als genehmigt". (mietwohnung, mieten)
- Fußnote im Text: Beträge gem. § 40 iVm § 30 Abs. 1 ab 1.1.2025 (Bek. v. 14.11.2024) — konsistent mit Dynamisierungshinweis.

### KfW 455-B — kfw.de …/Altersgerecht-Umbauen-Investitionszuschuss-(455) [curl + Browser]
- „Diesen Zuschuss können Sie nicht mehr beantragen." / „Wegen der hohen Nachfrage sind die Fördermittel für Maßnahmen zur Barrierereduzierung bereits ausgeschöpft. Ab sofort können Sie daher keine Anträge mehr im Produkt … (455-B) stellen."
- „Laufende Anträge nicht betroffen" — laufende werden bearbeitet; bei erfüllten Voraussetzungen Zusage, damit ist der Zuschuss „reserviert", Auszahlung nach Nachweis.
- „Sollten im Jahr 2027 erneut Bundesmittel … bereitgestellt werden, wird eine Antragstellung wieder möglich sein." (bedingt, nicht zugesichert)
- „Sie können einen Antrag nur stellen, wenn Sie noch nicht mit Ihrem Vorhaben begonnen haben."
- Verweis auf 159 als Alternative. — (zuschuss, bad, wanne)

### KfW 159 — kfw.de …/Altersgerecht-Umbauen-(159)
- „Kreditbetrag: bis zu 50.000 Euro je Wohneinheit"; Laufzeit bis 30 Jahre, bis 10 Jahre Zinsbindung.
- „Die Förderung steht unter dem Vorbehalt verfügbarer Haushaltsmittel. Ein Rechtsanspruch hierauf besteht grundsätzlich nicht."
- „Sprechen Sie vor dem Abschluss von Lieferungs- oder Leistungsverträgen oder dem Kaufvertrag mit einem Finanzierungspartner …"
- FAQ (JSON-LD, gerendert): Einbau/Nachrüstung „durch ein Fachunternehmen des Bauhandwerks" (Material über Bauherrn möglich, über dessen Rechnung förderfähig); „Kombination der Förderungen für die gleiche Maßnahme ist nicht möglich."
- Ausschlüsse (Roh-HTML): Umschuldungen, „Nachfinanzierungen bereits begonnener oder abgeschlossener Vorhaben", Unterhaltungselektronik. Maßnahmen aus Pflegeversicherung/Pflege-Pflichtversicherung ausgeschlossen; Ausnahme: verschiedene Maßnahmen (z. B. Badumbau Zuschuss, Treppenlift Kredit).
- Förderbereich 3 nennt „Treppenlifte, Senkrecht-, Hebe- oder Plattformlifte installieren". — (zuschuss, bad, wanne)

### BMG Zuschüsse zur Wohnungsanpassung — bundesgesundheitsministerium.de/pflege-zu-hause/zuschuesse-zur-wohnungsanpassung
- „für Pflegebedürftige der Pflegegrade 1 bis 5 auf Antrag bis zu 4.180 Euro"; Zweckformel wie § 40 Abs. 4.
- Beispiele: „Türverbreiterungen oder fest installierte Rampen und Treppenlifte, aber auch für den pflegegerechten Umbau des Badezimmers".
- Mehrpersonen: „bis zu viermal 4.180 Euro, also bis zu 16.720 Euro"; >4 Personen anteilig; Beispiel Wohngemeinschaft 2.090 €/Person.
- Zweitzuschuss: „kann auch ein zweites Mal gewährt werden, wenn die Pflegesituation sich so verändert hat, dass erneute Maßnahmen nötig werden." — (zuschuss, bad, tuerbreiten, wanne)

### § 554 BGB (gesetze-im-internet.de/bgb/__554.html) und § 20 WEG (woeigg/__20.html)
- § 554 Abs. 1: Anspruch auf Erlaubnis baulicher Veränderungen, die „dem Gebrauch durch Menschen mit Behinderungen … dienen"; entfällt bei Unzumutbarkeit für den Vermieter; Abs. 2: zum-Nachteil-Abweichung unwirksam. — (mietwohnung, bad, wanne, tuerbreiten)
- § 20 Abs. 2 WEG: jeder Wohnungseigentümer kann „angemessene bauliche Veränderungen verlangen", die dem Gebrauch durch Menschen mit Behinderungen dienen; Beschluss im Rahmen ordnungsmäßiger Verwaltung. — (mietwohnung)

### Pflegegrad-/Verfahrensquellen
- **§ 33 SGB XI:** Leistungen auf Antrag; Vorversicherungszeit „in den letzten zehn Jahren … mindestens zwei Jahre". (hilfsmittel, pflegegrad)
- **§ 14 SGB XI:** Pflegebedürftigkeitsbegriff (gesundheitlich bedingte Beeinträchtigungen der Selbständigkeit). (pflegegrad)
- **§ 15 SGB XI:** Schwellen 12,5–<27 (PG 1), … ab 70–<90 (PG 4), 90–100 (PG 5). (pflegegrad)
- **§ 18 SGB XI:** Auftrag an MD „innerhalb von drei Arbeitstagen ab Eingang des Antrags"; Abs. 3: Gutachterliste u. a. „wenn innerhalb von 20 Arbeitstagen ab Antragstellung keine Begutachtung erfolgt ist". (pflegegrad)
- **BMG Pflegegrade:** „Bearbeitungsfrist … beträgt 25 Arbeitstage"; verkürzte Frist „von einer Woche" in benannten Fällen. (pflegegrad)
- **§ 84 SGG / § 87 SGG:** Widerspruch/Klage „binnen eines Monats". (hilfsmittel, pflegegrad)

### Hilfsmittel-/Verbrauchsquellen
- **BMG Pflegehilfsmittel:** technische Pflegehilfsmittel „wie beispielsweise einem Pflegebett, Lagerungshilfen oder einem Notrufsystem" vs. Verbrauchsprodukte; leihweise Überlassung; 25-Euro-Deckel genannt. (hilfsmittel, hausnotruf×2, rollator)
- **GKV-Spitzenverband p_himi:** „Aufwendungen … ab dem 01.01.2025 monatlich … 42 Euro nicht übersteigen (§ 40 Abs. 2 SGB XI)", Kostenerstattung möglich, darüber hinaus selbst tragen. (hilfsmittel)
- **GKV Hilfsmittelverzeichnis:** Produktgruppen-Logik nachweisbar. (hilfsmittel, rollator)
- **VZ Pflegehilfsmittel:** „maximal 42 Euro im Monat" (Verbrauch), 25 €/10 % Zuzahlung, Befreiung; **keine** veraltete 40-€-Nennung mehr auf der Seite. (hilfsmittel)
- **VZ Hausnotruf:** „Kosten … im Basistarif meist zwischen 27 und 40 Euro monatlich"; „Seit dem 1. April 2026 … 27 Euro monatlich" Übernahme; „Der Medizinische Dienst prüft"; „Der Hausnotrufanbieter muss Vertragspartner der Pflegekasse sein"; Zusatzleistungen privat. (hausnotruf×2, hilfsmittel)

### Verhinderungspflege/Tagespflege-Quellen
- **§ 39 SGB XI:** Ersatzpflege „für längstens acht Wochen je Kalenderjahr". 
- **§ 41 SGB XI:** Tages-/Nachtpflege Gesamtwerte je Kalendermonat: PG2 „721 Euro", PG3 „1 357 Euro", PG4 „1 685 Euro", PG5 „2 085 Euro"; inkl. notwendiger Beförderung. Artikelwerte (721/1.357/1.685/2.085) deckungsgleich.
- **§ 37 SGB XI Abs. 2:** „Die Hälfte des bisher bezogenen Pflegegeldes wird während einer Kurzzeitpflege nach § 42 und während einer Verhinderungspflege nach § 39 …" weitergezahlt — Artikelzitat korrekt.
- **§ 42a SGB XI:** „Gesamtleistungsbetrages von insgesamt bis zu 3 539 Euro je Kalenderjahr (Gemeinsamer Jahresbetrag)".
- **BMG Entlastungsleistungen:** „Entlastungsbetrag in Höhe von bis zu 131 Euro monatlich (also insgesamt bis zu 1.572 Euro im Jahr)", auch für PG 1.
- **BMG Tagespflege:** „Kosten für Unterkunft und Verpflegung sowie gesondert berechenbare Investitionskosten müssen … grundsätzlich privat getragen werden."

## Aktualisierte Prüfdaten (eingespielt)

`checked_at` → `2026-10-19` nur für heute neu abgerufene Originale; Hersteller-/Portalseiten (Malteser, TK, pflege.net, treppenliftwissen, nullbarriere, din18040, licht.de, Desideria, sanitätshaus.net, pflege-einstieg.de, gesund.bund.de, VZ Widerruf/Mobilitätshilfen/Hilfsmittel-beantragen/Treppenlifte, Vergleichsportal, BeWo, Awin-eigene) bleiben auf ihrem letzten realen Prüfstand:

| Artikel | Aktualisierte Quellen | Fließtext-Datumskorrekturen |
|---|---|---|
| treppenlift-zuschuss | alle 5 (§40, 455-B, 159, BMG, §554) | „14.10.2026"→„19.10.2026" (Tabelle, Abschnitt, FAQ) |
| bad-umbau-barrierefrei | alle 5 | „Am 14. Oktober 2026"→„Am 19. Oktober 2026" (Abschnitt+FAQ) |
| wanne-zur-dusche | alle 5 | „Am 14. Oktober 2026"→„Am 19. Oktober 2026" |
| hilfsmittel-pflegekasse | alle 10 | „Abrufstand vom 16. Oktober 2026"→„19."; Bild-Caption 16.10.→19.10. |
| treppenlift-mietwohnung | §554, §20 WEG, §40 (3 von 7) | „Stand der Prüfung: 16.10.2026"→„19.10.2026" |
| pflegegrad-antrag | §33, §14, §15, §18, §84, §87, BMG (7 von 10) | Bild-Caption „Abruf 16.10.2026"→„19.10.2026" |
| verhinderungspflege-tagespflege | §39, §37, §41, §42a, §30, BMG×2 (7 von 8) | Caption „Stand 16.10.2026"→„19.10.2026" |
| treppenlift-kosten | §40 (1 von 3) | — (Herstellerpreise 14.10. bleiben) |
| treppenlift-mieten | §40 (1 von 6) | — |
| rollator | §40, BMG, §61, GKV (4 von 8) | — |
| hausnotruf-kosten | VZ Hausnotruf, BMG (2 von 4) | — |
| hausnotruf-sturz | VZ Hausnotruf (1 von 3) | — |
| tuerbreiten | BMG, §554, §40 (3 von 5) | — |
| beleuchtung | §40 (1 von 5) | — |

## Grenzen

- Diese Prüfung ist Quellen- und Sachstandsverifikation, **keine Bewilligungszusage** und keine individuelle Förderberatung. Alle Artikel formulieren dies bereits korrekt.
- KfW-455-B-Status ist volatil (Budget-abhängig); erneuter Check beim nächsten Förderlauf.
- KfW-159-Bedingungen (technische Mindestanforderungen im Detail) sind auf der Produktseite verlinkt, aber nicht als Volltext abgerufen; der Content behauptet nur das, was auf der Produktseite/FAQ sichtbar ist (Fachunternehmen, keine Eigenleistung/Nachfinanzierung, keine Kombination gleiche Maßnahme) — das ist belegt.
- Landesprogramme: im Live-Content bewusst nicht als geprüft dargestellt („individuell prüfen") — das bleibt korrekt, hier gab es nichts nachzuziehen.
