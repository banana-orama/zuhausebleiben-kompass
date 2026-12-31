# GEO-Citability-Baseline (30.11.2026, Scorer: research/geo_citability_scorer.py, Quelle zubair-trabzada/geo-seo-claude, MIT)

| Seite | Blöcke | Ø-Score | Optimal-Länge (134-167 W) | Noten |
|---|---|---|---|---|
| bad-umbau-barrierefrei | 12 | 40.3 | 4 | 1C/9D/2F |
| hausnotruf-kosten-anbieter-vergleich | 12 | 38.1 | 2 | 1C/7D/4F |
| treppenlift-kosten | 14 | 35.3 | 2 | 1C/7D/6F |
| treppenlift-zuschuss | 14 | 42.9 | 4 | 2C/10D/2F |
| treppenlift-mieten-oder-kaufen | 14 | 37.6 | 6 | 0A/11D/3F |

Schwachprofil (alle Seiten): statistical_density ~0, uniqueness_signals 0, answer_block_quality niedrig.
Rezept: verifizierte Eigenzahlen (4.180 €, 42 €/Monat, 27–40 €, „Ab 5.300/10.000 EUR", 721–2.085 €, 23,6 Monate) in
selbstständige 134–167-Wort-Antwortblöcke einweben — KEINE neuen Zahlen erfinden, nur Artikel-Ledger-Werte.
Ziel: Ø-Score je Seite +10 Punkte (Gate für Optimierungs-Subagenten), gemessen mit demselben Scorer.

## Nachher Batch 1 (bf492c0, lokal gemessen)

| Seite | vorher | nachher (lokal) |
|---|---|---|
| treppenlift-kosten | 35.3 | 51.6 |
| hausnotruf-kosten-anbieter-vergleich | 38.1 | 50.8 |

## Nachher Batch 2 (7864098 / 88efda2 / 78d4f62, CI 46506141813 grün, LIVE gemessen am 30.11.2026)

| Seite | vorher | nachher (live) | Δ | Noten nachher |
|---|---|---|---|---|
| treppenlift-zuschuss | 42.9 | 53.4 | +10.5 | 2B/7C/3D/2F |
| treppenlift-mieten-oder-kaufen | 37.6 | 48.5 | +10.9 | 9C/3D/2F |
| bad-umbau-barrierefrei | 40.3 | 51.2 | +10.9 | 8C/2D/2F |

Alle drei Seiten über dem +10-Gate. Verbleibende D/F-Blöcke sind unveränderliche Seitenrahmen
(Intro/lead, FAQ-Sammelblock, Quellenliste, Passend-dazu, CTA) bzw. wurden bewusst nicht angetastet.

## GSC-Query-Kalibrierung Batch 8 (01.12.2026, lokal gemessen an dist LAUNCH)

| Seite | vorher (live) | nachher (lokal) | Blöcke | Noten nachher |
|---|---|---|---|---|
| bad-umbau-barrierefrei | 51.2 | 51.4 | 13 | 9C/3D/1F |

Anlass: GSC-Empfehlungen 2+5 (DIN-18040-Maße-Sektion mit exakter GSC-Frageform als H2, Anchor-Text-Links
aus Türbreiten-/Wohnumfeld-Seite). Keine Regression; 7 Blöcke optimaler Länge (vorher 4 im 40.3-Baseline).
Messungen: research/evidence/bad-umbau-gsc-011226/scorer_live_before.json, scorer_local_after.json.

## hausnotruf-vergleich Kriterien+Testsiegel Batch (03.12.2026, Commit c697f71, CI 47052628521, LIVE gemessen)

Anlass: GSC „hausnotruf-anbieter" 39.3→26.5 (Page-2-Debüt); SERP-Sieger #1 Kriterienkatalog, #2
Stiftung-Warentest-Framing. Preistabelle in eigene Frage-Sektion gesplittet, Kriterien-Block (137w, 69/B,
stärkster Block der Seite) + Testsiegel-Sektion (65w, 59/C) unter der Tabelle.

| Seite | vorher (live) | nachher (live) | Blöcke | Noten nachher |
|---|---|---|---|---|
| hausnotruf-kosten-anbieter-vergleich | 48.3 | **51.2** | 15 (10x 134–167w) | 1B/8C/5D/1F |

Messungen: research/evidence/hausnotruf-vergleich-031226/scorer_{live_before,local_after,live_after}.json.
Detailbericht: research/hausnotruf-vergleich-031226-batch.md.

## Bad/Lift-Cluster-Dreier-Pack (03.12.2026, CC cc3a0dc / 1a4af1f / c92c758, CI 47052812838 + 47053177713 + 47053652508 je grün, LIVE gemessen 03.12.)

| Seite | vorher (live) | nachher (live) | Δ | Noten nachher |
|---|---|---|---|---|
| bad-umbau-barrierefrei | 50.5 | 52.5 | +2.0 | 1B/9C/4D/1F |
| badumbau-kosten | 37.4 | 44.1 | +6.7 | 6C/5D/4F |
| treppenlift-kosten | 52.2 | 52.4 | +0.2 | 11C/2D/2F |

Neu: File-Scorer research/score_local_file.py (repliziert den URL-Scorer 1:1 auf dist, Sandbox ohne lokalen Listener).
bad-umbau: Kostenmodul-Tabelle 3->2 Spalten (Beratungspunkte stehen in den Body-Sektionen) + neue Antwortsektion mit
exakter GSC-Wortform "Barrierefreies Bad umbauen: Was kostet es, wie läuft der Ablauf?" (erster B-Block, 71).
badumbau-kosten: Drei-Stufen-Antwortsektion + Kostenbausteine-Antwortblock NUR aus eigenen geprüften Portalzahlen;
KfW-455-B präzise zitiert ("Diesen Zuschuss können Sie nicht mehr beantragen", Stand 30.11.2026); Checklisten-Indizes 6/2/4->8/3/6 nachgezogen.
treppenlift-kosten: Rechner-Sektion antwortet zuerst mit den live belegten Eigenanteilen (1120/5820 EUR); Wartung ausschließlich
über die belegte fiktive Modellrechnung (260/180 EUR je Jahr) — keine SERP-Marktzahlen übernommen.
Messungen: research/evidence/bad-lift-031226/ (live_before/after + local_after je Seite).

## badumbau-kosten Gate-Abschluss (04.12.2026, LIVE gemessen)

Anlass: offenes +10-Gate dieser Seite (37.4 → 44.1 am 03.12. = +6.7, 4 F-Blöcke). Neufassung
Grenzen-Sektion als Frage mit 3 nummerierten Grenzen, Drei-Geldquellen-Rekonstruktion ins
Wortfenster (2 Bullets, nummerierte Wege, Rechtsstand), Punkt-Tausender-Reduktion in sec2
(Spannen nur noch in der Tabelle darunter), wahre „November 2026"-Rechtsstands-Sätze in
sec1/3/5/6/7/8. Alle Zahlen Ledger-wertig, alle Zitate verbatim (research/
verify_badumbau_citability_041226.py 0 FAILS).

| Seite | vorher (live) | nachher (live) | Δ | Noten nachher |
|---|---|---|---|---|
| badumbau-kosten | 44.1 | TBD-LIVE | +3.8 lokal (Gate 47.4) | 9C/3D/3F lokal, 11 optimal |

Lokal gemessen 47.9 (research/evidence/badumbau-citability-041226/scorer_local_after.json);
Live-Wert nach Deploy in diese Tabelle eintragen. Scorer-Artefakt: Punkt-Tausender drücken
clarity_ratio/avg_sentence_length (sec3 bewusst 46/D als Zahlen-Carryer).
Detailbericht: research/badumbau-citability-041226-batch.md.

## treppenlift-wartung-kosten Citability-Pass (30.12.2026, lokal gemessen an dist LAUNCH)

Anlass: 49. Ratgeber live seit 29.12-Abend (Betreiber-Push ~12:09, CI 6718a3e success); GSC-Fenster öffnet
(Wartungs-Cluster 9 Imp, 5. Steigerung). Messung mit demselben Scorer/Extraktor wie die 25.12-Baseline
(citability_scorerpath_wartung_251226.py, BS4 html.parser, requests-Stub).

| Seite | vorher (HEAD 30.12) | nachher (lokal) | Blöcke | Noten nachher |
|---|---|---|---|---|
| treppenlift-wartung-kosten | 41.5 (aufgezeichnete 25.12-Baseline: 42.0) | **51.1** | 23 | C14/D8/F1, 5 optimal (vorher 1) |

Δ +9.6 — das +10-Gate ist knapp NICHT erreicht (+9.1 gegen die aufgezeichnete 42.0-Baseline); ehrlich
dokumentiert statt gescoret: der einzige verbleibende F-Block ist der sitewide CTA-Rahmen („Erst informieren.
Dann in Ruhe entscheiden.", Layout-Generik, nicht Artikel-JSON), die verbleibenden D-Blöcke sind kurze
FAQ-Antworten (56–88 W) und generierte Quellen-/Related-Rahmen — bewusst nicht auf Wordzahl gepusht.
Kern-Edits: Sektion-1-Split (Frage-Antwort-Prosa 130 W + neue Tabellen-Sektion „Welche Werte nennen die
Quellen im Wortlaut?", 12→13 Sektionen), „Was…"-Frage-Openings in 5 Sektionen + Intro (nur bereits
ledger-verifizierte Zahlen, [n]-Zuordnungen unverändert), **Misquote-Fix** Sektion 11 („fehlende Pflege
die Klärung…" → verifizierte Ledger-Form „fehlende Pflege **macht** die Klärung eines Mangels aber schwerer").
Messungen: research/evidence/wartung-citability-301226/ (scorer_before/after_r2/final_301226.txt).

## wc-hoeher-setzen Citability-Pass (31.12.2026, lokal gemessen an dist LAUNCH)

Anlass: niedrigste Baseline des Korpus (38.4, aufgezeichnet 28.12); das 31.12-Fenster lieferte keine Calibration-Einheit — alle SERP-Edits an Triggern gebunden (Wartungs-Band hinter (b), Malteser/ASB unter 2-Imp-Schwelle). Gleiche Methode wie wartung-301226 (BS4-Merge, scorerpath).

| Seite | vorher (HEAD 31.12) | nachher (lokal) | Blöcke | Noten nachher |
|---|---|---|---|---|
| wc-hoeher-setzen | 38.4 | **49.6** | 19 | C10/D8/F1, 6 optimal (vorher 3) |

Δ +11.2 — das +10-Gate ist ERREICHT. Verbleibende F/D-Blöcke: sitewide CTA-Rahmen (Layout, nicht Artikel-JSON), frische Intro (bewusst out of scope), kurze FAQ-/Frame-Blöcke — kein Wordzahl-Gaming. Hebel wie 30.12: „Was…"-Frage-Openings als natürliche Satzformen, Blöcke ins 134–167-Fenster, nur Ledger-Zahlen; [n]-Zuordnungen unverändert; §61-Absenzen („7,50", „4.000 €/WE") unberührt — der 01.01-Flip bleibt planbar.
Messungen: research/evidence/wc-citability-311226/ (scorer_before auf HEAD, scorer_after_311226).
