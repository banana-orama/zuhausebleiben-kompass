# Wochenbericht 2026-12-11 (KW 50, Cron 16:47)

Berichtszeitraum: 05.12.–11.12.2026 · Vorgänger: WOCHENBERICHT-041226.md · Live-State-Verify: `research/verify_live_state_111226b.py` · GSC-Rohdaten: `research/evidence/wochenbericht-111226/gsc_weekly_raw.json`

## HEADLINE-ASKS (Betreiber, alle Vorbereitungen fertig)

1. **`git push origin main` — 5er-Stapel wartet (ältester Commit 4064bf9 von heute früh):** cap-3-Fix (4064bf9) · NEU badumbau-mietwohnung, 46. Ratgeber (1266ba9) · Citability-Rewrite badumbau-mietwohnung 37.9→50.9 (39fb885) · Launch-State (5a1e6c2) · End-CTA-Template-Wording (80715b5, dieser Lauf). Push ist im Cron geblockt (`approvals.cron_mode: deny`). **Dauerhaft: `approvals.cron_mode: approve` in ~/.hermes/config.yaml** — dann übernimmt der nächste Lauf Push + CI-Wait + Live-Readback + IndexNow automatisch.
2. **Stape-Kündigung: Bestätigungsklick in Mail 11810** („Confirm your cancellation request", 11.12. 07:49) — Betreiber-Akt, agent-fähig nicht möglich. Falls die Kündigung NICHT von dir war: Konto prüfen. Passt zum Client-side-GA4-Pivot (Server-Drafts dormieren produktionsneutral).
3. Unverändert: **ADCELL-GO** (Registrierung mit Joint-Controller-Zustimmung = Betreiber-Akt; erschließt HIRO 9440 + Pflegehase 10690), **Awin-Login-Readback** (Lifta 40988/Malteser 112616/Aroundhome 68536), **Lifta-Telefonat 12.01.** (Vorbereitung: lifta-januar-onepager-071226.md, GA4-Zahlen vor dem Termin frisch ziehen).

## Produktion diese Woche

| Artefakt | Stand | Commit |
|---|---|---|
| Region 10 „Brandenburg" (10. Region) | **live**, 200 + index,follow + in Sitemap (heutiger Live-Readback) | 4631dcc |
| Citability-Rewrite treppenlift-kurvige-treppe (36.3→47.9 scorerpath, +11.6) | **live** (Deploy + Live-Readback 24 Needles + IndexNow 09.12) | dfb521f |
| NEU badumbau-mietwohnung (Mieter-Badumbau, 46. Ratgeber, SVG-Routen-Diagramm) | gebaut + komplett ge-gatet, **unpushed** | 1266ba9 |
| Citability-Rewrite badumbau-mietwohnung (37.9→50.9, +13.0) | gebaut + ge-gatet, **unpushed** | 39fb885 |
| End-CTA-Template-Wording („vermittelt keine Angebote" stale gegen aktive Placements → ehrliche Formulierung) | gebaut + ge-gatet, **unpushed** (dieser Lauf) | 80715b5 |
| Kündigungs-Crosslink-Trigger (a04fb63) + cap-3-Restore (4064bf9) | **live** | pushed |

Bilder: 1 neues SVG (badumbau-mietwohnung-routen, Generator mit Box-Overlapp-Gate, Vision 2×) — ungepushed; kurvenlift-Seitenlayout-TOC-Fix betrifft alle 45 Artikel-TOCs (live).

## Website/Domain (Live-Verify 11.12. 16:47)

- Homepage 200, Sitemap 200 (**67 locs live**), llms-full.txt 200, robots.txt mit Sitemap-Direktive.
- **Deploy-Lücke = exakt der 5er-Stapel:** badumbau-mietwohnung.html live 404, lokale Sitemap 68 locs mit Artikel. Alles andere live identisch.
- Regionen: Brandenburg/Saarland/NRW alle 200 index,follow (10 ausgebaut); Hub regional.html noindex.
- Kurvenlift-Artikel 200 index,follow mit dem Rewrite-Deploy.

## Search Console (autorisiert via gcloud ADC, dataState=final)

| Fenster | Impressions | Clicks | Ø Position |
|---|---|---|---|
| Woche 30.11.–06.12. | 35 | 0 | 51,8 |
| Vorwoche 23.11.–29.11. | 37 | 0 | 62,3 |
| 30T 07.11.–06.12. | 147 | 0 | 60,2 |

Top-Seiten (Woche): hausnotruf-kosten-anbieter-vergleich 19 Imp · bad-umbau-barrierefrei 14 Imp · Homepage 1 Imp auf **Position 7**. 11.12-Tagesfenster (Miner, f4ab9ee): 5 neue Queries, badumbau erstes Imp-Plus 2→4, Kündigungs-Cluster mappt weiter auf die Vergleichsseite (d8d9519-Trigger fällig), /hausnotruf-vergleich Imp-Hochwert 29. **0 Clicks im gesamten 30T-Fenster — ehrlich: Traffic-Phase ohne Klicks.**

## Leads/Umsätze

**Nicht verfügbar** — keine Zahlungseingänge, keine Lead-Übergabe-Nachweise. Live-Placements unverändert: Malteser 112616 (2 Placements auf hausnotruf-vergleich + hausnotruf-sturz), Aroundhome 68536 (Bad-Cluster). Partner-Klick-Messung bleibt laut Measurement-Policy aus (kein Zähler, keine Null behauptet).

## Token/Toolkosten

**Nicht verfügbar** (kein Verbrauchsmesszugang). Keine Ausgaben, keine Verträge, keine Budgets berührt; Stape-Server-Container dormiert produktionsneutral (0 Referenzen im Build).

## Mailbox (Routine 16:47)

Keine Partnermails seit der 14:23-Routine (kein Jelezov-Terminvorschlag, keine Awin-/Artefact-/Malteser-/Aroundhome-Antwort). Bekannt/dokumentiert: Stape-Kündigungsbestätigung (11810, → Headline-Ask 2), linkvetor-Absage gesendet (Sent 185), Conversion-Tracking-Anfrage Haki Beadini (11812) = Tobias' bestehende Beratung, vorgelegt. keeps-and-creeps-CI-Fails = Fremdprojekt-Noise.

## Diese Lauf-Einheiten (Cron 16:47)

1. **End-CTA-Template-Wording (80715b5):** die sitewide End-CTA-Zeile „Unser Portal vermittelt derzeit noch keine Angebote." war stale gegen die aktiven Partner-Placements (seit 25.11. Aroundhome) und widersprach dem korrekten Prelaunch-Block. Neue Formulierung: „Unser Portal vermittelt selbst keine Anfragen an Fachbetriebe; gekennzeichnete Partnerplatzierungen finden Sie, sofern geschaltet, am Seitenende." Gates same-commit: test_articles je Artikel Positiv+Negativ, test_site sitewide 0× auf der stale Phrase. Nebefix: test_site-PASS-Label leitet den Build-Modus jetzt aus der Homepage-robots-Meta ab (druckte vorher fälschlich „PREVIEW" auf LAUNCH-dist).
2. **GSC-Wochenpull** (gsc_weekly_111226.py) — Zahlen oben, Roh-JSON committed.
3. **Live-State-Verify** (verify_live_state_111226b.py) — Deploy-Lücke exakt vermessen.
4. Stale-Script-Befund dokumentiert: `research/verify_region_nrw_content_131126.py` Needle „keine Angebote vermittelt" 0× auf der LIVE-NRW-Seite und 0× im JSON — Needle stale, NRW-Seite selbst korrekt (Forschungsscript, kein CI-Gate).

## Nächste Priorität

1. **Nach Push:** CI-Wait + Live-Readback + IndexNow für den 5er-Stapel (neue Artikel-URL + Rewrite-Needles + End-CTA-Wording live verifizieren).
2. Danach GSC-Messbänder: badumbau Imp-Plus verfolgen (2→4), kurvige-Treppe Frage-H2-Effekt, kündigen-Zuordnung nach d8d9519-Crosslink (erst künftige Fenster lesbar).
3. MV-RL-Refresh 01.01.2027 (MV-RL endet 31.12.2026) steht als Kalendereinheit.
4. Betreiber-Akte: Headline-Asks oben.
