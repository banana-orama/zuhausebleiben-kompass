# Wochenbericht 2026-12-25 (KW 52, Cron 16:47)

Berichtszeitraum: 19.12.–25.12.2026 · Vorgänger: WOCHENBERICHT-181226.md · GSC-Wochenpull: `research/gsc_weekly_251226.py` · Roh-JSON: `research/evidence/wochenbericht-251226/gsc_weekly_raw.json` · Bestand: **48 Ratgeber live, 8 druckbare Checklisten, 10 ausgebaute Regionen — Sitemap live 70 locs** (+1: 48. Ratgeber).

## HEADLINE-ASKS (Betreiber, alle Vorbereitungen fertig)

1. **`git push origin main` — Stapel jetzt 4 Commits:** `e186361` (**49. Ratgeber treppenlift-wartung-kosten** — aus dem neuen GSC-Query-Treffer „treppenlift wartung kosten“ gebaut, alle Gates grün) · `32b2bb2` + `e8c7e89` (ops/launch-state/ready-to-fire) · `4f4de16` (dieser Bericht + GSC-Wochenpull). Bis zum Push zeigt die Live-Seite 48 Ratgeber; der Ratgeber ist fertig gebaut, nicht sichtbar. Push ist im Cron geblockt (`approvals.cron_mode: deny`). **Dauerhaft: `approvals.cron_mode: approve`** — dann übernimmt der nächste Lauf Push + CI-Wait + Live-Readback + IndexNow selbst (Muster wie bei deinem 21.12-Push, dessen Readback sauber durchlief).
2. Unverändert, je einmalig: **ADCELL-GO** (HIRO 9440 + Pflegehase 10690 — Terms heute ohne Login re-verifiziert, unverändert), **Awin-Login-Readback** (40988/112616/68536 — Bewerbungsstatus um 68536 weiterhin ohne Login nicht ablesbar), **Versand-Freigabe D1/D2/D4** (Textfasser-Fassung 16.12), **Stape-Kündigungs-Klick** (Mail 11810), **Connectively-Konto**, **GSC-UI-Index-Diagnose** (Vault-Login: /treppenlift-kosten.html + /hausnotruf-kuendigen.html + Homepage-Abdeckung in einer Sitzung), **END-FRAME-Bestätigung** (Vorschlag 13.12: Gates 15.01./15.02./31.03.2027).

## Produktion diese Woche

| Artefakt | Stand | Commit |
|---|---|---|
| **48. Ratgeber „Überbrückungsbetrag Pflegekasse“** (PNOG § 39 SGB XI: 3.539 € GJB-Höhe, VP-Staffel 1.100/1.650/2.375/3.000 je PG, § 42a entfällt, Akut-Notdienst erst 01.01.2028 — Konkurrenz datiert hier falsch) | **live** (Push + Readback + IndexNow 200×4) | c258d32 |
| **PNOG-Switch auf hausnotruf-uebernahme** (Entlastungsbetrag: bis 31.12.26 131 €/Monat, ab 01.01.27 393 €/Kalendervierteljahr nur PG 2–5; PG-1-Übergang § 144 Abs. 8 bis 30.06.2028) | **live** — Deadline 01.01.2027 fristgerecht bedient | dd5b29d + 18b3593 |
| PNOG-Korrekturen (nutzer-flagged): ÜBB gemeinsamer Topf, Pflegebegleitung 01.07.2028, Pflegenotdienst § 39a erst 01.01.2028 | **live** | 7626a04 + 7794268 |
| Förder-Prüflauf 21.12 (52 curl-Assertions, Browser-455-B/159): **null sachliche Abweichungen**; VZ-PDF-404-Fix + 3 KfW-Zitier-URL-Fixes; 159-Zins 2,92 % | **live** | e82bb3b |
| EStRG-2027-Status (amtliche TO 120-122, 13.–15.01.2027: **0× EStRG-Beratungspunkt**) + NotfVRG-Screen (Nr. 383: SGB XI nur §§ 18c/53d/106c — unser Content 0× betroffen) | **live** | c149e8e + a223fb7 |
| bad-umbau-barrierefrei: Antrag-vor-Umbaubeginn-Absatz (§ 40 SGB XI Abs. 7) + **H2/Anchor-Split in Sektion „Antrag vor dem Umbaubeginn stellen“** | **live** | dc5d399 + dea5570 |
| wohnumfeld: query-Verbreiterung „barrierefrei umbauen“ (KfW+Pflegekasse-Composite-Abschnitt) | **live** | 8aa045f |
| LinkedIn-Entwürfe 23.12 (3 je Cluster, nur Ledger-Zahlen; Posting = Betreiber-Akt) | fertig, unpushed-Richtlinie dokumentiert | bf07de1 |
| **49. Ratgeber treppenlift-wartung-kosten** (GSC-Trigger, 13 Quellen verbatim 37/37, § 35a live + Reform-Status, SVG, Baseline 42.0) | **gebaut + Gates grün, wartet auf Push** | e186361 |
| Ready-to-Fire-010127-Einheit (PNOG-Verkündungs-Readback #5/#6 **Fall B**, KfW-455-B **Fall a-Signal** 25.12 verbatim, MV-RL, § 61) | startklar fürs 01.01.-Fenster | d649b38 + e8c7e89 |

Bilder: 1 neues SVG (49. Ratgeber, KI-Illustration). PNOG-BGBl-Verkündung: **weiter ausstehend** (Readback #6 am 25.12, gii-Stand weiterhin Nr. 383 v. 14.12.).

## Website/Domain (Live-Verify 25.12, 16:5x)

- Homepage 200 `index,follow` (last-modified 25.12 11:06 UTC) · Sitemap 200 (**70 locs**) · llms-full.txt 200 (898.118 chars, Stand 25.12-Deploy; +42k ggü. 17.12 durch PNOG-Flip/Split-Ausbau) · badumbau-Split-Sektion live · PNOG-Artikel live mit korrektem Fall-B-Wortlaut („amtliche Verkündung … stand bei unserer Prüfung aus“).
- **Deploy-Lücke = exakt der wartende Stapel:** `/treppenlift-wartung-kosten.html` 404 auf live (commit `e186361`, unpushed), Korpus prüft 0× Wartungs-Slug bei 1× PNOG-Flip-Satz — konsistent, kein Defekt.

## Search Console (autorisiert via gcloud ADC, dataState=final)

| Fenster | Impressions | Clicks | Ø Position |
|---|---|---|---|
| Woche 14.12.–20.12. | 11 | 0 | 54,5 |
| Vorwoche 07.12.–13.12. | 31 | 0 | 58,7 |
| 30T 19.11.–18.12. | 136 | 0 | 59,7 |

**19. Wochenfenster in Folge 0 Clicks; 25. Null-Click-Fenster in der täglichen 9-Tage-Sicht.** Weihnachtstief: Query-Imp 10 → 6 (tägliche Sicht). Top-Seiten 30T: hausnotruf-vergleich 76 Imp/Ø 61,9 · bad-umbau-barrierefrei 57/58,2 · treppenlift-kosten 2/45 · **Homepage erstmals wieder mit Zeile (1 Imp, Pos 7 — vermutlich Marken-Query)**. Neue Query im 9-Tage-Fenster: „treppenlift wartung kosten“ (1/97; 60d 64–66) → hat den 49. Ratgeber ausgelöst. „barrierefreies bad umbau“ 2/14,5 — Bestwert-Band trägt auch im Wochenfenster.

## Messbänder/Trigger-Status

- **Gerätekosten-Spalte (c4581aa) + wohnumfeld-Verbreiterung (8aa045f): Erfolgsmessung weiter verschoben** — Fenster enthalten nur Null-Tage/1 query-anonymen Imp; Messung erst mit Imp-Tag-Rückkehr.
- **/treppenlift-kosten.html: Null-Fenster-Serie (8) endete** — aber auf der neuen Wartungs-Query, nicht auf dem Kosten-Kern; Umplanung ruht weiter auf der GSC-UI-Index-Diagnose (Vault-Login). /hausnotruf-kuendigen.html: 8. negative Messung.
- **Gate-1-Projektion (15.01.2027, falls END-FRAME bestätigt wird):** aktuell 0 Clicks gesamt, Wochen-Imp 11–31 (< 100) — beides verfehlt der Kriteriumslinie bei Fortsetzung des Trends. Konsequenz nach Vorschlag: Content-Cron in Wartemodus, Distribution-Kanäle zwingend statt optional. Bestätigung/Anpassung bleibt dein Akt.

## Partner-Status (Öffentliche Profile, ohne Login, 25.12 re-verifiziert)

- **Malteser 112616:** 10 € CPL Vor-Ort-Beratungstermin unverändert; **Infomaterial zeigt post-promo erstmals „0,25 € CPL für ausgewählte Premiumpartner“** (das 1-€-Fenster endete 31.10.) — der monetäre Pfad bleibt der Beratungstermin; 2 Placements live auf den Hausnotruf-Seiten, unangetastet (Traffic-Phase-Regel).
- **Aroundhome 68536:** „fester Prozentsatz (im Regelfall 30 %)“ unverändert; Bewerbungsstatus weiterhin nur mit Awin-Login ablesbar.
- **Lifta 40988:** „50 € pro validem Lead oder 500 € pro generiertem Auftrag“, Cookie 30 Tage — unverändert. **Telefonat am 12.01.2027** (One-Pager fertig, `operations/lifta-januar-onepager-071226.md`); das Telefonat ist mit deiner Freigabe im Repo dokumentiert (`operations/lifta-januar-call-041226.eml`).
- **ADCELL (public):** HIRO „50,00 € pro Lead“, Cookie 90 Tage · Pflegehase „25,00 € pro Lead“ — unverändert; GO weiterhin offen.
- Traffic-Phase-Regel unverändert: keine neuen Partner-Pushes, Live-Placements laufen.

## Leads/Umsätze

**Nicht verfügbar** — keine Zahlungseingänge, keine Lead-Übergabe-Nachweise, keine Impressions-zu-Kontakt-Pfade messbar (Partner-Klick-Messung laut Policy aus). Keine Null als Messung.

## Token/Toolkosten

**Nicht verfügbar** (kein Verbrauchsmesszugang). Keine Ausgaben, keine Verträge, keine Budgets berührt; Stape-Server-Container dormiert produktionsneutral.

## Mailbox + Stehender Selbst-Audit (Cron 16:47)

- **Sent-Ordner (letzte 7 Tage): 0 ausgehende Mails** — jüngster Sent-Eintrag bleibt UID 1037 (Lifta-Telefonat-Zusage, dokumentiert 30.11/04.12, Repo-Beleg `operations/lifta-januar-call-041226.eml`). **Kein Treffer auf persönliche Zeitbindung im Audit-Fenster → kein VORFALL.**
- **Drafts: leer.** INBOX: leer im Listing (letzte bekannte Mail 11830 linkvetor-Pitch aus Vorwoche nicht mehr gelistet — Mailbox wurde zwischenzeitlich geleert/archiviert; keine neuen Partner-/Awin-/Malteser-/Aroundhome-/Lifta-Mails sichtbar; der 14:23-Lauf buchte heute „mailbox clean“).

## Diese Lauf-Einheiten (Cron 16:47)

1. GSC-Wochenpull (Fenster 14.12–20.12 / 07.12–13.12 / 30T) — Roh-JSON committed.
2. Partner-Terms-Refresh ohne Login (Malteser/Aroundhome/Lifta/HIRO/Pflegehase — alle oben verbatim).
3. Live-Verify (Homepage/Sitemap/llms-full/Deploy-Lücke), Mailbox-Audit, dieser Bericht.

## Nächste Priorität

1. **Betreiber-Push** (Stapel 3) → danach übernimmt die gebaute Acceptance automatisch: CI-Wait mit SHA-Assertion, Live-Readback des 49. Ratgebers, IndexNow (Artikel + Homepage).
2. **01.01.2027-Fenster (startklar):** PNOG-Verkündungs-Readback → Fall A: Flip-Karte ausführen; Fall B: date-certain-Arbeit (§ 61-Zuzahlungsklasse 7,50/15 €, MV-RL-Refresh nach Geltungsende 31.12.2026) + KfW-455-B-Sweep mit dem belegten Fall-a-Signal (keine Beträge ohne Live-Beleg).
3. GSC-UI-Index-Diagnose (Vault-Login) für beide Null-Seiten + Homepage-Abdeckung — danach Treppenlift-Umplanung und weitere On-Page-Züge.
4. EStRG-Re-Verifikation vor/nach der TO 120-122 (13.–15.01.2027); PNOG-BGBl-Readback läuft täglich im 14:23-Cron.
5. Betreiber-Akte: Headline-Asks oben.
