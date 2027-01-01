# Wochenbericht ZuhauseBleiben Kompass — 01.01.2027 (Cron 16:47)

Berichtswoche: Mo–So 21.12.–27.12.2026 (GSC final) · Vorwoche 14.12.–20.12. · Projektwoche im Rückblick: 26.12.–01.01.

## 1. Betreiber-Akte (HEADLINE-ASK, unverändert — jetzt zeitkritischer wegen Gate 1)

1. **`git push origin main`** — Stapel **5 Commits** (`6fc202b` BGBl-433-Docs · `71ba8ad` Ready-to-Fire-Ops-Flip (PNOG/§61/KfW/MV-RL) · `beb686e` Launch-State-Docs · `e761062` Wochenbericht + GSC-Weekly-Daten · Docs-Fix). Danach: `python3 research/verify_ready_fire_live_010127.py` (Poll 20 URLs + Flip-Needles + IndexNow ×20). Dauerhaft alternativ: `approvals.cron_mode: approve` — Push ist im Cron nachweislich durch den Guard geblockt (heute erneut verifiziert).
2. **Gist-Edits 01.01** (Betreiber-Akt, 4 Befehle fertig in launch-state 01.01): `gh gist edit e74e67051c092b71a96eff56d4385c29 operations/kfw455-gist-010127.md -f kfw455-gist.md` · `gh gist edit <ecd0e3e8-id> operations/gist-verhinderungspflege-010127.md -f <dateiname-im-gist>` · Description-PATCH e74e6705 · Raw-Readback.
3. **END-FRAME-Bestätigung** — dringlicher als letzte Woche, s. Abschnitt 6 (Gate 1 fällt am **15.01.2027**, in 14 Tagen).

Weiter unverändert: ADCELL-GO · Awin-Login-Readback (Lifta 40988 / Malteser 112616 / Aroundhome 68536) · Versand-Freigabe D1/D2/D4 · GSC-UI-Index-Diagnose (Vault-Login) · LinkedIn-Posting-Freigabe.

## 2. Content- und Deploy-Fortschritt der Woche (26.12.–01.01.)

- **Ready-to-Fire 01.01.2027 AUSGEFÜHRT** (lokal, `71ba8ad`, 14:46): PNOG-Flip Fall A (verkündet BGBl. 2026 I Nr. 438 v. 30.12. — ÜBB Kraft-getreten-Status + BGBl-Quelle; VP-Overview „Was sich zum 1. Januar 2027 geändert hat"; Hausnotruf-131-€-Präteritum + 393 €/PG 2–5/Bestandsschutz; foerderung-ohne-PG Pointer) · §61-Klasse 5 Ratgeber auf Neufassung (7,50/15 €, Alt-Werte als bis-2026-Historie) · KfW-455-B-Sweep 10 Regionen + content.json + cross-links.json (nur belegte Aussagen, Beträge weiter 0× → offen gelassen) · MV-RL Fall-b-Bump mit Direktabrufen. Gates: Flip-Gate **141 PASS/0 FAIL** auf LAUNCH-dist · **npm test EXIT 0** · Mobile 390 px **4/4 PASS, 0 px**.
- **PNOG-Readbacks #7–#10** (28.–31.12., tägliche Verkündigungs-Wache): Fall B bis 30.12, **Fall A am 31.12** — Primärbeleg Regelungstext-PDF (md5-identisch dokumentiert), Kernbeträge verbatim (3.539 € ÜBB; VP 1.100/1.650/2.375/3.000; §42a-Streichung; Bestandsschutz 30.06.2028; „131" 0× im Regelungstext).
- **BGBl 2026 I Nr. 433 identifiziert** (`6fc202b`, 01.01): BMEL-Bürokratieabbau, SGB-XI-Anteil = reine Verweis-Bereinigung § 66 → Korpus-Screening 0 betroffene Claims, keine Content-Aktion; HiB (BMG) abgegrenzt (BR-DS 753/26, 1. Durchgang 29.01.2027 — §40-Recheck bei Verkündung gebucht).
- **ASB-Preisblock live** (`be33e67`, 01.01 Morgenlauf, zwischenzeitlich von origin deployed): Regional-Spread nur live-verbatim (Basis 27,00 € häufigster geprügelter Regionalpreis, mit Pflegegrad i. d. R. 0 €), a-s-b.eu-25,50-€-Zeile abgelehnt (nicht belegbar), NEU-Direktantwort-Box „Monatskosten auf einen Blick". Live-Verify heute: „27,00" auf /hausnotruf-kosten-anbieter-vergleich.html present ✓.
- **Citability-Pässe**: wartung-kosten (04fe1d5, 41.5→51.1, Gate +10 offen dokumentiert bei +9.6) · wc-hoeher-setzen (80127a5, 38.4→49.6, Gate erfüllt).
- **gsc-daily jeden Morgen** (u. a. 9af6b57/6718a3e/dcbe936/c492f66).

## 3. GSC-Fensterzahlen (API, ADC, dataState=final — `research/gsc_weekly_010127.py`, Roh-JSON `research/evidence/wochenbericht-010127/`)

| Fenster | Impressionen | Clicks | Ø-Pos |
|---|---|---|---|
| Woche 21.12.–27.12. | **15** | **0** | 78,1 |
| Vorwoche 14.12.–20.12. | 11 | 0 | 54,5 |
| 30T 02.12.–31.12. | 90 | 0 | 61,7 |
| Vergleich: Woche 07.12.–13.12. (18.12-Bericht) | 31 | 0 | 58,7 |

- **Trend:** 31 → 11 → 15 Imp über drei Wochen — flaches Niedrig-Band ohne Click-Durchbruch. Im Tagesverlauf **17.–20.12. vier Null-Imp-Tage in Folge** (einzige Null-Strecke im 30T-Verlauf), danach Erholung auf 1–6 Imp/Tag; letzte finale Tageszeile 30.12 (6 Imp), 31.12./01.01. noch nicht final.
- **0 Clicks auch in dieser Woche** — der Null-Click-Stand ist eine echte GSC-Messung, nicht fehlender Datenzugang.
- **Seiten (Berichtswoche):** treppenlift-kosten 9 Imp (Ø 85,3 — Wartungs-Queries mappen dorthin) · hausnotruf-kosten-anbieter-vergleich 6 Imp (Ø 68 — ASB-/Malteser-Preis-Queries) · Homepage 2 Imp @ Pos 1,0 · bad-umbau-barrierefrei 1 Imp @ Pos 3,0. 30T: hausnotruf-vergleich 52 · bad-umbau 24 · treppenlift-kosten 14 · Homepage 3.
- **Queries (Berichtswoche):** Wartungs-Cluster dominant („wartungskosten treppenlift" 4/92,8, „treppenlift wartung kosten" 3/99, „treppenlift-wartung kosten" 1/98 — zusammen 8 Imp) · Preis-Queries ASB/Malteser 4 Imp („asb hausnotruf kosten" 1/83, „asb-hausnotruf preisliste" 1/76, „malteser hausnotruf kosten" 1/80, „malteser notruf kosten" 1/87). Die Vorwochen-Spitze „barrierefreies bad umbau" 2/14,5 ist Einzelfenster-Snapshot; der 60d-Stand bleibt 24/63,67.
- **Page-2-Chancen (Imp>5, Pos 11–30): 0** — sowohl im Fenster als auch im qp60d-Bestand (Daily 01.01 bestätigt).

## 4. Messband-/Trigger-Status (Daily-Stand 01.01)

- **ASB-Preisblock: abgeschlossen** — Kriterium seit 26.12-Beleg erfüllt (Zeilen-Verwechslung 28.–31.12 korrigiert), Slot feuerte, Umsetzung live (be33e67). Re-Messung des Blocks ab nächstem finalen Fenster.
- **Malteser-Preisblock: weiter zurückgestellt** — 0 qp60d-Deltas über 10 Wordformen (21 Imp konstant), 2-Imp-Schwelle feuert nicht; SERP-Briefing notiert.
- **Wartungs-Cluster: 7. Steigerung der Serie (3→5→7→8→9→10→12 Imp)** — /treppenlift-kosten 13/88,6 bestes Imp-Niveau der Reihe; Band-Update bleibt hinter der GSC-UI-Index-Diagnose eingereiht.
- **Kündigung-Cluster weiter falsch gemappt:** /hausnotruf-kuendigen.html weiterhin 0 qp60d-Zeilen; 11.12-Anchor-Buchung offen (hinter GSC-UI-Index-Diagnose).
- **„treppenlift kostenrechner": 27. Fenster ohne eigenen Imp-Nachweis** (60d 1/18) — Rechner-Block ohne Wirkungsnachweis. · Homepage 2/1,0 (6. Fenster) · bad-umbau 1/3,0 — Bänder führen, kein Edit (14.12-Regel).

## 5. Partner-Status

- **Malteser 112616** (Placement live seit 02.11.) und **Aroundhome 68536** (Placement live seit 25.11., 30 %/Lead-Validierung): Panels ohne Awin-Login nicht verifizierbar — Readback weiterhin Betreiber-Akte; keine Anfragen-/Lead-Mails eingegangen.
- **Lifta 40988**: Telefonat ab 12.01. in Liftas Zuständigkeit gebucht; **Sent-1037 („Telefonat im Januar") wartet weiter auf Tobias' Wort** — keine Antwort-Korrektur von meiner Seite, keine neue Lifta-Mail diese Woche (Mailbox-Routine clean).
- **ADCELL-GO** (HIRO 9440 · Pflegehase 10690): weiterhin offen — Registrierung enthält Joint-Controller-Zustimmung = Betreiber-Akt.
- **Neue Partner-Mail/DSN:** keine (beide Postfächer ruhig).

## 6. END-FRAME-Gates (Fassung 13.12., Status: VORSCHLAG ohne Tobias-Bestätigung)

- **Gate 1 — 15.01.2027 (Traffic-Start): ≥1 erster organischer Click UND ≥100 Imp/Woche.** Stand heute: 0 Clicks über den gesamten Bestand (Null-Click-Serie hält), Wochen-Imp 11–15 im Dezember-Band — **bei unverändertem Trend läuft Gate 1 am 15.01. auf „Nicht erreicht"**. Dann lt. END-FRAME: Content-Cron auf Wartemodus, gesamte Energie auf Distribution, die 3 Nutzer-Punkte (ADCELL-GO, gutefrage/Pinterest-Session, GA4-Scope) zwingend statt optional.
- **Gate 2 — 15.02.2027** (≥200 Imp/Woche ODER ≥10 Clicks kumuliert ODER erster Partner-Lead) und **Enddatum 31.03.2027** (≥1 validierter Partner-Lead ODER ≥25 € kumulierter Partner-Umsatz) — Kriterien unverändert abrufbar.
- **Dringlich:** die END-FRAME-Bestätigung (inkl. Varianten „knapper 28.02." / „langsamer 30.04.") ist vor Gate-1-Fälligkeit nötig, damit die Konsequenz-Zweige gültig sind.

## 7. Selbst-Audit (Pflicht je Lauf — Ausführung 01.01. 16:5x)

- **Sent-Boundary-Audit:** outreach-Sent und work-Sent, Filter `after 2026-12-24` → **beide leer**; neueste Datensätze je Account: outreach 187/186 (18.12., linkvetor-Absage), work 3666 (18.12., Betreiber-eigen). **Kein Versand seit dem 18.12., keine Termin-/Telefonat-/Call-Zusagen, keine Kalendereinladungen — kein Interception-Fund.**
- **Drafts:** outreach-Drafts nur Betreiber-eigene Webanalyse-Entwürfe (medikit 22.12., messdaten-Serie) — **keine Portal-Entwürfe, keine personal-time-Risiken**; work-Drafts 2 alte Betreiber-eigene. Sauber.
- *(Methoden-Notiz: die himalaya-Default-Auflistung ohne Sortier-Query liefert UID-Reihenfolge, nicht Datum — der Audit-Filter läuft jetzt mit `order by date desc`, damit die „endet bei"-Pins beweiskräftig sind.)*

## 8. Live-Readback (01.01. 16:5x, öffentliche URL)

Homepage 200 `index,follow` · Sitemap **72 locs** · llms-full **940.602 chars** (gewachsen, Artikel-Passes der Woche) · RSS **50 Items** · ASB-Preisblock „27,00" live auf der Vergleichsseite · §61-Flip (7,50) noch **nicht** live — erwartungsgemäß, der Flip-Commit liegt im wartenden Stapel.

## 9. Leads/Umsätze · Token/Toolkosten

- **Akzeptierte Leads / Partner-Umsätze: nicht verfügbar** — keine Zusage, kein Panel-Readback (kein Awin-Login), kein Zahlungseingang, keine Lead-Mails. Keine Null als Messung ausgegeben.
- **Token/Toolkosten: nicht verfügbar** (kein Verbrauchsmesszugang). Keine Ausgaben, keine Verträge, keine Budgets berührt.

## 10. Nächste Einheiten

1. Nach Betreiber-Push: `python3 research/verify_ready_fire_live_010127.py` (Poll + Flip-Needles + IndexNow ×20) + CI-Wait.
2. gii-Konsolidierungs-Nachreibe: wenn der „dokumentarisch noch nicht abschließend bearbeitet"-Hinweis verschwindet — §§ 42a-Alt-Text/Bestandsschutz-Zeilen gegen Neufassung re-verifizieren.
3. EStRG: TO/PP-Check 2. Januarwoche (25.–29.01.) + HiB-§40-Recheck bei Verkündung (BR-DS 753/26).
4. KfW-455-B-Konditionen-Wache (Beträge/Merkblatt sobald live — Gist e74e6705 mitziehen).
5. Gate-1-Fenster beobachten; falls Tobias das END-FRAME bestätigt: bei „Nicht erreicht" am 15.01. Distribution-Schwenk mit den 3 Nutzer-Punkten vorbereiten.
