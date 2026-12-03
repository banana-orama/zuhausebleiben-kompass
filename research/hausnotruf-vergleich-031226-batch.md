# Batch-Protokoll: hausnotruf-kosten-anbieter-vergleich — Kriterien-Abschnitt + Testsiegel unter der 7-Verbände-Tabelle (03.12.2026)

**Anlass:** GSC-Miner 03.12. (Fenster 23.11.–01.12.): „hausnotruf-anbieter" 39.3 → **26.5** (erste Page-2-Position
der Domain, 2 Imp), zeitlich nach der 7-Verbände-Tabelle (a571231, live 02.12.). SERP-Analyse: #1
(hausnotruf-vergleichen.com) gewinnt über Kriterienkatalog (Laufzeit, Kündigung, Geräterückgabe, DSGVO),
#2 (hausnotruf-ratgeber.de) über Stiftung-Warentest-Sieger-Framing. → Kriterien-Abschnitt + verifiziertes
Testsiegel unter der Tabelle (Empf. 1 des 03.12.-Runs).

**Änderung (Commit c697f71):**
1. **Preistabelle in eigene Frage-Sektion verlagert** (H2 „Welche Preise nennen die großen Hausnotruf-Verbände?"),
   Tabelleninhalt/Note unverändert aus a571231 übernommen. Grund: der Block „Anbieterlandschaft" war durch
   die Tabelle auf 255 Wörter angewachsen (Scorer-Note F/26) und zog die Seiten-Citability down.
2. **Kriterien-Abschnitt** (H2 in Frageform) direkt unter der Tabelle: 1) Laufzeit/Mindestvertragsdauer,
   2) Kündigung/Fristen + Widerruf, 3) Geräterückgabe, 4) Datenschutz — **nur mit im Artikel bereits
   belegten Quellen [3] (Malteser monatlich kündbar zum Monatsende) und [4] (VZ Widerruf)**; Geräterückgabe
   und Datenschutz ohne Quellen-Pendant bewusst zahlenfrei als „vor Vertragsabschluss schriftlich klären"
   formuliert, keine konkreten Zahlen/„DSGVO-Ansprüche" erfunden. Block = 137 Wörter (134–167-Optimalbande).
3. **Testsiegel-Sektion** (H2 „Was sagt der Stiftung-Warentest-Test von 2018?", 65 Wörter): siehe Verifizierung.
4. Checklisten-/Spec-Sektionsindizes nachgezogen: build-checklists.mjs (ul 5→8, table 2→5) +
   tests/checklists.spec.mjs (Mirror-Map gleiche Indizes).
5. Quellen [13] test.de und [14] ASB-LV Saarland angehängt (beide checked_at 2026-12-03).
Lead, H1, Title, FAQ-Bestand: unverändert.

## Testsiegel-Verifizierungsentscheid (03.12.2026, live gefetcht, Evidence in research/evidence/hausnotruf-vergleich-031226/)

**Entscheidung: EINGEFÜGT — mit strikter Attribution und Alters-Kennzeichnung.**

Verifiziert (HTTP 200, HTML gesichert):
- **[13] test.de** (test_de_hausnotruf_2018.html): „Hausnotruf: Wer Oma hilft, wenn sie stürzt", 23.08.2018,
  „Testergebnisse für 9 Hausnotrufdienste 08/2018", Getestete-Liste inkl. **Arbeiter-Samariter-Bund**,
  „Neun Hausnotrufdienste im Test – von befriedigend bis mangelhaft", „Kein Anbieter ist uneingeschränkt
  zu empfehlen." (Detail-Noten-Tabelle paywalled — daher steht das Einzelurteil NICHT auf test.de-Fuß).
- **[14] ASB Landesverband Saarland** (asb_saarland_testsieger_2018.html, 14.11.2018): „ASB-Hausnotruf
  Testsieger bei Stiftung Warentest … Unter den neun geprüften Diensten wurde der ASB als einziger mit der
  Note 2,7 bewertet und somit Spitzenreiter in der Reihe der größten Anbieter."

Bewusst NICHT verwendet:
- asb.de/unsere-angebote/hausnotruf: redirectet live auf die alte Bundesseite „pflege-zu-hause"
  (canonical-Check), **Testsieger-Claim steht dort nicht mehr** — die Bundesseite ist als Beleg ungeeignet
  (gesichert: asb_hausnotruf_bundesseite.html).
- ASB-Bundes-Magazin-PDF (publikationen.asb.de, „TESTSIEGER … BEFRIEDIGEND (2,7), Ausgabe 8/2018") als
  Konsistenz-Beleg geprüft, aber die Saarland-Meldung als öffentliche HTML-Quelle bevorzugt.
- Drittplattformen (seniorenrat.de, produkte-im-test.de u. a.) nicht zitiert.

Artikel-Wortlaut trennt deshalb sauber: test.de-Fakten (9 Dienste, 8/2018, Urteilsspanne befriedigend bis
mangelhaft, „kein Anbieter uneingeschränkt zu empfehlen") werden berichtet; **„Testsieger" + Note 2,7
(Befriedigend) ausschließlich „nach Darstellung des ASB" mit Marker [14]**; plus Staleness-Hinweis
(„Test stammt von 2018; Tarife, Verträge und Services können sich geändert haben"). Kein eigenes Testurteil
des Portals, Transparenz-Sektion unangetastet.

## Citability (Scorer research/geo_citability_scorer.py, Messpunkte in evidence/)

| Messung | Ø-Score | Blöcke | 134–167w-Blöcke | Noten |
|---|---|---|---|---|
| live vorher (03.12., scorer_live_before.json) | **48.3** | 12 | 7 | 7C/2D/3F |
| lokal nach (LAUNCH dist, scorer_local_after.json) | 51.2 | 15 | 10 | 1B/8C/5D/1F |
| **live nach Deploy (scorer_live_after.json)** | **51.2** | 15 | 10 | 1B/8C/5D/1F |

Gate „>= 51,0 halten": **erfüllt (51.2)** — gleichzeitig gegenüber dem Live-Ist von heute Morgen (+2.9)
und gegenüber dem im Auftrag genannten 51,0-Stand (+0.2). Stärkster Block der Seite ist jetzt der
Kriterien-Block (137w, 69/B). Neu in F/D: „Anbieterlandschaft" (111w, 37/D) und Tabellen-Sektion
(144w, 44/D) — Strukturpreis der Abspaltung, akzeptiert.

## Gates (Ist-Ergebnis, 03.12.2026)

- npm run build:launch: PASS (65 Seiten, 9 Checklisten)
- test_site.py / test_articles.py / test_cross_links.py / test_titles_meta.py: PASS
- npm run test:partner: ALL PASS
- npm run test:consent: **22 passed** (nach Index-Nachzug in checklists.spec.mjs; vorher 1 fail wegen
  Sektionsindex-Verschub — Mirror-Map war Teil der definierten Update-Pflicht im Spec-Kommentar)

## Deploy & Readback

- Commit **c697f71**, CI **47052628521 success** (38s), Deploy live auf github-pages.
- Live-Readback (live_readback.py): **32/32 Needles PASS** auf https://zuhausebleiben-kompass.de/
  hausnotruf-kosten-anbieter-vergleich.html — beide neuen H2, Kriterien-1–4, Testsiegel-Wortlaut mit
  [14]-Attribution im Satz, Quellen [13]/[14] mit „geprüft 2026-12-03", robots index,follow, H1 count 1,
  11 Sektionen, Sitemap-Eintrag ok, home 200, llms-full.txt enthält Kriterien-H2.
- IndexNow: 200 für Artikel, Checklisten-Seite, Home.
