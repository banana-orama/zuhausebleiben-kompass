# Wochenbericht 2026-12-18 (KW 51, Cron 16:47)

Berichtszeitraum: 12.12.–18.12.2026 · Vorgänger: WOCHENBERICHT-111226.md · GSC-Wochenpull: `research/gsc_weekly_181226.py` · Roh-JSON: `research/evidence/wochenbericht-181226/gsc_weekly_raw.json`

## HEADLINE-ASKS (Betreiber, alle Vorbereitungen fertig)

1. **`git push origin main` — Stapel jetzt 3 Commits** (f5298b8 PNOG-BR-Readback · **c670c3d PNOG-FLIP: Bundesrat-Zustimmung 18.12. auf die Live-Seiten** · a7972bd Wochenbericht-Commit; die GSC-Daily-Commits 5344c17/79add21 sind bereits auf origin/main). Der Flip ist gebaut, 34/0-Gate + npm test ALL PASS; bis zum Push zeigt die Live-Seite korrekt den Stand „BR-Beratung vorgesehen". Nach Push läuft der Ready-to-Fire-Readback `research/verify_pnog_flip_live_181226.py` (CI-Wait-Poll + 2 Flip-Seiten + Sitemap/llms + IndexNow) automatisch durch. Push ist im Cron geblockt (`approvals.cron_mode: deny` — heute frisch gegen ~/.hermes/config.yaml verifiziert). **Dauerhaft: `approvals.cron_mode: approve`** — dann übernimmt der nächste Lauf Push + Acceptance selbst.
2. **Versand-Freigabe D1/D2/D4** (je Mail einzeln, einmalig) — Drafts textfertig, Fassung 16.12., D4 trägt seit dem Flip den Beschluss-Stand.
3. Unverändert: **ADCELL-GO** (HIRO 9440 + Pflegehase 10690), **Stape-Kündigungs-Klick** (Mail 11810), **Awin-Login-Readback** (40988/112616/68536), **Connectively-Konto** (Betreiber-Akt), **GSC-UI-Index-Diagnose** (Vault-Login — jetzt der engste Analytik-Engpass, siehe unten), **END-FRAME-Bestätigung** (Vorschlag vom 13.12.: Gates 15.01./15.02./31.03.2027, wartet auf deine Bestätigung/Anpassung).

## Produktion diese Woche

| Artefakt | Stand | Commit |
|---|---|---|
| Briefing 47 „Hausnotruf-Kostenübernahme Pflegekasse" (47. Ratgeber + SVG-Antragsfluss) | **live** (Deploy-Acceptance 8/8 am 17.12) | 7dd1d20 |
| Echo-Korrektur „ab Pflegegrad 1" auf der Vergleichsseite (4 Stellen, Vor-2023-Portal-Echo) | **live** | 7dd1d20 |
| PNOG-Trigger 15.12.: Verhinderungspflege-Gist ecd0e3e8 (2 Tabellenfehler korrigiert) + 2 Artikel auf BT-Beschluss 11.12. | **live** | 0f252b2 |
| EStRG-2027-Status-Check steuerlich-absetzen (Referentenentwurf → Gesetzentwurf 21/8235, „nicht verabschiedet", 8 Quellen re-verifiziert) | **live** | 08fa2ba |
| Gerätekosten-/Zubehör-Spalte in der 7-Verbände-Tabelle (nur belegte Werte, 10 Quellen live re-verifiziert, KEINE SERP-Werte) | **live 17.12**, Readback 8/8 + IndexNow ×6 | c4581aa |
| Outreach-Pack-Refresh D1–D5 (Kontakte verifiziert, pressengers tot → connectively aktiv, Vertrauensblock v2) | fertig, **Versand wartet auf Freigabe** | 0ff6e7b |
| **PNOG-FLIP: BR-Zustimmung 18.12.** (2 Artikel + D4 + Gist auf Beschluss-Stand, Entlastungsbetrag-PG1-Kompromiss 30.06.2028 notiert) | gebaut + Gate 34/0 + npm test 0, **unpushed** | c670c3d |
| Gist-Refresh 14.12 (KfW-455-B-Tracker + §40-Gist: 3 Rechtsgrundlagen-Fehler korrigiert) | live (Gist) | — |
| END-FRAME-Vorschlag (Enddatum + 3 Messgates) | vorgelegt 13.12, wartet Tobias | — |

Bilder: 1 neues SVG (`hausnotruf-uebernahme-antrag.svg`, KI-unterstützt, mit Abruf-Datum in der Caption). Bestand insgesamt: **47 Ratgeber, 8 druckbare Checklisten, 10 ausgebaute Regionen** — Sitemap live 69 locs.

## Website/Domain (Live-Verify 18.12, 16:5x)

- Homepage 200 index,follow · Sitemap 200 (**69 locs**) · llms-full.txt 200 (855.775 chars, Stand 17.12-Deploy) · badumbau-mietwohnung.html 200 (letzte Woche noch Deploy-Lücke, seit dem Stapel live) · PNOG-Artikel 200.
- **Deploy-Lücke = exakt der heutige Flip:** live tragen beide Artikel noch „abschließende Beratung im Bundesrat ist für den 18. Dezember 2026 vorgesehen" — korrekt bis zur Verkündung des Beschluss-Ablaufs heute, aber der BR-Zustimmungs-Stand geht erst mit dem Push live.

## Search Console (autorisiert via gcloud ADC, dataState=final)

| Fenster | Impressions | Clicks | Ø Position |
|---|---|---|---|
| Woche 07.12.–13.12. | 31 | 0 | 58,7 |
| Vorwoche 30.11.–06.12. | 35 | 0 | 51,8 |
| 30T 14.11.–13.12. | 165 | 0 | 59,1 |

**18. Fenster in Folge 0 Clicks.** Top-Seiten der Woche: hausnotruf-vergleich 17 Imp/Ø 63,5 (schwächstes Ø-Band der Reihe) · bad-umbau-barrierefrei 14 Imp/Ø 52,9 (beste Ø-Werte seit Messbeginn, u. a. „barrierefreies bad umbau" 3/35,3 = Reihenbestwert, „badumbau barrierefrei" 2/21,0 zweites Band-Fenster). Top-Query: „badumbau" 5/50,8.

Negative Erst-Messungen ehrlich gebucht (18.12-Ledger): **Kündigungs-Kopierblock** (live 14.12) 1. voll lesbare Messung 0 qp-Imps (60d-Basis 0) · **Treppenlift 2. Null-Fenster** (60d: 7 Imp, kein Strukturwechsel). Beide Seiten brauchen dieselbe Index-/Abdeckungs-Diagnose → die GSC-UI-Sitzung (Vault-Login) ist jetzt der engste Analytik-Engpass; keine weiteren On-Page-Aktionen ohne sie (Regel aus dem 18.12-Ledger). Gerätekosten-Spalte (live 17.12) wird erst ab den nächsten Fenstern lesbar.

## Leads/Umsätze

**Nicht verfügbar** — keine Zahlungseingänge, keine Lead-Übergabe-Nachweise. Live-Placements unverändert: Malteser 112616 (2 Placements auf Hausnotruf-Seiten), Aroundhome 68536 (Bad-Cluster). Partner-Klick-Messung laut Measurement-Policy aus (kein Zähler, keine Null behauptet). Lifta-Telefonat steht für 12.01. (One-Pager fertig).

## Token/Toolkosten

**Nicht verfügbar** (kein Verbrauchsmesszugang). Keine Ausgaben, keine Verträge, keine Budgets berührt; Stape-Server-Container dormiert produktionsneutral (Kündigungs-Klick offen bei Tobias).

## Mailbox (Routine 16:47)

Keine Mails seit der 14:23-Routine (neueste bleibt 11830 linkvetor-Pitch — heute kurz abgesagt, Sent-Beleg 187). Keine Partner-/Awin-/Malteser-/Aroundhome-/Lifta-Mails, keine neue DSN.

## Diese Lauf-Einheiten (Cron 16:47)

1. **GSC-Wochenpull** (`gsc_weekly_181226.py`) — Zahlen oben, Roh-JSON committed.
2. **Ready-to-Fire-Live-Readback für den Flip** (`research/verify_pnog_flip_live_181226.py`): Poll bis Flip-Satz live, Positive/Absenzen/Quellen-Link/Sitemap/llms + IndexNow — nach Betreiber-Push ein Befehl.
3. Mailbox-Routine, Live-Verify, dieser Bericht.

## Nächste Priorität

1. **Nach Betreiber-Push:** Acceptance-Script ausführen (CI-Wait + Live-Readback der Flip-Seiten + IndexNow).
2. **01.01.2027:** PNOG-Inkrafttreten-Refresh (inkl. Entlastungsbetrag-PG1-Kompromiss 30.06.2028, Verkündungs-/BGBl-Check) + MV-RL-Refresh (Geltungsende 31.12.2026) im selben Fenster.
3. GSC-UI-Index-Diagnose (Vault-Login) für /hausnotruf-kuendigen.html + /treppenlift-kosten.html in einer Sitzung — danach entscheiden Treppenlift-Umplanung (2/2 Wochen) und weitere On-Page-Züge.
4. EStRG BT-2./3.-Lesung-Trigger; Beschluss-DS 727/26(B)-Readback sobald publiziert.
5. Betreiber-Akte: Headline-Asks oben.
