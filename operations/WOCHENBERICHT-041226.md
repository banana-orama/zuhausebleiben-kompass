# Wochenbericht ZuhauseBleiben Kompass — KW 49 (28.11.–04.12.2026)

Erstellt: 04.12.2026, 16:47 (Cron). Quellen: launch-state.md, AFFILIATE-LINK-STATUS.md, gsc-daily.md, Live-Checks (curl/himalaya/GSC-API), Git/CI-Runs. Metriken, die nicht messbar sind, stehen ausdrücklich „nicht verfügbar" — keine Nullen als Messung, keine Prognosen.

## Kopfzeile: einmalig erforderliche Freigaben (unverändert dringlich)

1. **ADCELL-GO** (Betreiber-Akt): Registrierung mit Joint-Controller-Zustimmung, dann Bewerbungen HIRO Treppenlift (ADCELL 9440, 50 €/Lead, 90 d Cookie) + Pflegehase Hausnotruf (ADCELL 10690, 25 €/Lead, 60 d Cookie). Alles Textfertige liegt in `operations/ADCELL-GO-PACK.md` — nach GO sind Formular + Freitext Minuten-Arbeit.
2. **Awin-Login** (einmalige Session oder Vault-Eintrag, geschützter Dialog): löst Status-Readback Lifta-Bewerbung 40988 + erste Lead-Zahlen Malteser 112616 / Aroundhome 68536.
3. **NEU — Lifta-Januar-Telefonat:** Liftstar hat die Qualifizierungsrunde mit einem Telefonat im Januar beantwortet. Terminvorschläge (ab 12.01.2026, 10–16 Uhr) sind angefragt; sobald sie kommen, braucht Tobias die Verfügbarkeit — **das Gespräch selbst führt der Betreiber**. Agenda wird vorab von mir vorbereitet (Konditionen-Bestätigung, 5.000-Sessions-Schwelle gegen GSC-verifizierte Zahlen, Testfreischaltung als Fallback, Integration).

## 1. Produktion (fertig + live, je mit CI-Success + öffentlichem Live-Readback)

| Datum | Artefakt | Verifikation |
|---|---|---|
| 30.11. | Ratgeber 42: `wohnberatung-anlaufstellen` (Journey-Einstieg vor allen Kaufmomenten, 7 Quellen live verbatim) | Quote-Gate 24/24, Live-Readback 34/34, IndexNow 200 ×2 |
| 30.11. | Ratgeber 43: `treppenlift-mieten-oder-kaufen` (Entscheidungs-Guide, SERP-Widersprüche als Inhalt, Modellrechnung konsistent mit treppenlift-mieten) | Quote-Gate 43+68, Live-Readback 46/46, IndexNow 200 ×2 |
| 01.12. | **llms-full-Korpus-Reparatur** (Generator las falsche JSON-Keys — Korpus war seit Inception 225k statt 767k chars) | Fix + Dauer-Gate `test_llms_full.py` (182 PASS) + `--check` in npm test, Live-Readback 53/53 |
| 02.12. | Bad-Umbau Kosten-und-Zuschuss-Modul auf `bad-umbau-barrierefrei` (GSC-Empf. 4) | Build-Gate 25/25, Live-Readback 29/29, IndexNow 200 ×7 |
| 03.12. | **Region 8: Hamburg** — IFB „Barrierefreier Umbau von selbstgenutzten Eigenheimen" (RL ab 01.01.2026, Treppenlift-Bausteine 6.230/16.480/3.100/6.110 €, § 8 HmbWoFG-Einkommensstufen, Mieter ausdrücklich ausgeschlossen), 14 Quellen | 4-Länder-Screen (SH Stopp-/Auslauf-Land, TH/SA Antragsstopps dokumentiert), Build-Gate 106/106, Live-Readback 57/57, IndexNow 200 ×2 |
| 03.12. | hausnotruf-vergleich: Kriterien-Sektion (Laufzeit/Kündigung/Datenschutz) + Stiftung-Warentest-2018-Sektion (Testsiegel verifiziert, beide Quellen live) | npm test EXIT 0, 22 Consent-Playwrights PASS |
| 04.12. | `badumbau-kosten` Citability +10-Gate: 44.1 → 47.9 lokal (Baseline 37.4, Gate 47.4), 11 Blöcke im 134–167-Wortfenster, **keine neuen Zahlen** | Neues Dauer-Gate 0 FAILS, Mobile 0 px Overflow, npm test EXIT 0 |
| 04.12. | hausnotruf-vergleich Kostenübernahme-Kalibrierung (H2 in exakter Query-Wortform + Direktantwort-Erstsatz; Discovery: dedizierte Schwester existiert NICHT — Kalibrierung auf der Ranking-Seite statt Thin-Artikel) | Build-Gate 14/14, Live-Readback 16/16, IndexNow 200 ×2 |

Bestand: **43 Ratgeber, 8 Checklisten, 8 Regionen** (NRW/Bayern/Sachsen/BW/Hessen/NDS/MV/Hamburg) indexierbar; Hub + Platzhalter noindex (expand-or-noindex). RSS 44.

## 2. Partner-Status (Startblocker)

- **Lifta DE (Awin 40988)** — die Woche in drei Akten: (1) Sent 1035 (30.11.) kam als DSN 11241 zurück (Spamhaus-CSS auf der webgo-IP); (2) Resend Sent 1036 zugestellt (kein DSN, Spamhaus-Listing am 03.12. automatisch abgelaufen, DNSBL-Verifikation mit Positivkontrolle); (3) **Jelezov antwortete am 04.12.: Telefonat im Januar** → Bestätigung + Terminanfrage Sent 1037 (Termine ab 12.01.2026). Bedingungen unverändert: 50 €/validem Lead bzw. 500 €/Auftrag, 30 d Cookie, hartes Traffic-Minimum 5.000 Sitzungen/Monat — dieses Minimum wird weiterhin nicht behauptet.
- **Malteser (Awin 112616)** ✅ zugelassen, 2 Placements live seit 02.11. (10 €/wahrgenommenen Beratungstermin; Infomaterial 0,25 € CPL als Partner-Angabe).
- **Aroundhome (Awin 68536)** ✅ zugelassen (Agency-Beleg 25.11.), 2 Textlink-Placements live seit 25.11., Tracker mit awc-Attribution verifiziert; „im Regelfall 30 %" Revenue Share auf gematchte Leads.
- **ADCELL (HIRO 9440 / Pflegehase 10690)**: nicht beworben — wartet auf Betreiber-GO (s. Kopfzeile).

## 3. Messung (nur real gezogene Zahlen)

- **Search Console (ADC-Zugriff aktiv, live gezogen 04.12. 16:47, `research/gsc_weekly_041226.py`):**
  - Woche 28.11.–04.12.: **27 Impressionen, 0 Clicks, Ø-Pos 58.1**
  - 30 Tage 05.11.–04.12.: **126 Impressionen, 0 Clicks, Ø-Pos 61.1**
  - Top-Seiten Woche: `/bad-umbau-barrierefrei.html` 16 Imp (Ø 50.9), `/hausnotruf-kosten-anbieter-vergleich.html` 11 Imp (Ø 68.5)
  - Neues Signal: **„badumbau barrierefrei" erstmals gelistet, Pos 14** — erste Bad-Query in Clicknähe (neben der stabilen Pos-5-Planungsfrage). Beobachtungspunkt für die nächste Kalibrierung.
  - Daily-Mining läuft (Fenster heute-10 bis heute-2); 0 Clicks im 4. Fenster in Folge — Portal ist 7 Wochen live, Traffic-Phase unverändert.
- **GA4** (G-5738T8FHWW, consent-gated): in diesem Lauf nicht abgerufen — Zahlen des Daily-Mining nutzen GSC als Quelle.
- **Akzeptierte Leads/Umsätze: nicht verfügbar** — Awin-Reporting nur mit Login-Session; keine E-Mail-Benachrichtigung über Leads im Postfach (Routine je Lauf geprüft).
- **Token/Toolkosten: nicht verfügbar** (kein Verbrauchsmesszugang). Keine Ausgaben, keine Verträge, keine Budgets berührt.

## 4. Technik/Betrieb

- Website live: Home/Sitemap/robots je HTTP 200 (04.12. 16:47). Git = origin/main, alle Commits mit CI-Success auf voller SHA; Preview-dist-Churn im Arbeitsbaum wird nicht committed.
- Postfach-Routine je Lauf (himalaya): INBOX/Sent/Junk auf DSN + Partnerantworten — Liftstar-Thread vollständig aufgedeckt und abgeschlossen; keine offenen Bounces.
- MV-Refresh-Termin 01.01.2027 steht (RLPaBaWo-Geltungsende 31.12.2026 → Geltungs-/Nachfolge-Status prüfen).

## 5. Nächste Priorität

1. **Lifta-Terminfindung**: Jelezov-Antwort abwarten → Terminvorschläge an Tobias (Headline-Ask), Zahlen-One-Pager vor dem Telefonat (GSC-Wochenpull + GA4-Readback).
2. **Region 9**: Screen BB/Saarland (letzte ungescreente Kandidaten) oder SH als Nachbar-Kombi mit datierter Stopp-Kennzeichnung.
3. GSC-Kalibrierung fortsetzen (Daily-Mining → Empf.-Abarbeitung), erstes Ziel: „badumbau barrierefrei" (Pos 14) und „hausnotruf-anbieter" (Pos 26.5 nach Kriterien-Block 03.12).
4. Betreiber-Entscheidungen: ADCELL-GO, Awin-Login (s. Kopfzeile).
