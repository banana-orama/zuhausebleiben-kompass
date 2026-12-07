# Lifta-Januar-Telefonat: Zahlen-One-Pager (Stand 07.12.2026, vor dem Termin FRISCH NACHZIEHEN)

Zweck: Vorbereitung des Januar-Gesprächs mit Boyan Jelezov (Liftstar Marketing GmbH) zur Bewerbung 40988.
Das Gespräch selbst ist Betreiber-Akt (Tobias). Dieses Dokument bündelt nur Zahlen, die in diesem Lauf
via GSC-API verifiziert wurden — keine Schätzungen, keine GA4-Werte ohne Betreiber-Sitzung.

## 1. Verifizierte GSC-Zahlen (ADC-Pull, dataState=final, gezogen 07.12. 22:xx)

Quelle: `research/evidence/lifta-onepager-071226/gsc_weekly_raw.json`, Script `research/gsc_weekly_071226.py`,
Domain-Property sc-domain:zuhausebleiben-kompass.de.

| Fenster | Impressionen | Clicks | Ø-Position |
|---|---|---|---|
| Berichtswoche 30.11.–06.12. | 26 | 0 | 47,4 |
| 30 Tage 07.11.–06.12. | 138 | 0 | 59,9 |
| Vorfenster 31.10.–29.11. | 114 | 0 | 63,1 |

Trend (ehrlich): Impressions 30 T vs. Vorfenster **+21 %** (114 → 138), Ø-Position **63,1 → 59,9**,
Clicks **0** — die sichtbaren Positionen liegen außerhalb der Clickzone; Snippet-Klicks sammeln wir nicht.

Seiten dieser Woche (Top 3): `/hausnotruf-kosten-anbieter-vergleich.html` 14 Imp/Pos 57,1 ·
`/bad-umbau-barrierefrei.html` 11 Imp/Pos 38,7 · Homepage 1 Imp/Pos 7.
Beste Einzel-Queries der Woche: „badumbau barrierefrei" Pos 14 (3. Listing in Folge),
„barrierefreies bad umbau" Pos 41,3, „hausnotruf kosten pflegegrad 2" Pos 32, „badumbau" Pos 57.

**Wichtig fürs Gespräch:** GSC-Impressions sind Search-Auftritte, **keine Sessions**. GA4-Sessions
(G-5738T8FHWW) sind ohne Betreiber-Google-Sitzung nicht abrufbar — vor dem Telefonat einmal frisch
ziehen (siehe §4) und als einzige Volumen-Angabe verwenden, nicht die Impressionen.

## 2. Position zur 5.000-Sessions-Schwelle (konsistent mit Sent 1035/1037)

- Die Schwelle ist **nicht erreicht und wird nicht behauptet** — auch im Januar-Gespräch nicht.
- Verhandlungsangebot bleibt Variante 2 aus der Qualifizierungsrunde: **Testfreischaltung mit
  vollständigen Traffic- und Lead-Daten ab Monat 1**; Alternativen: Rückkehr mit verifizierten Zahlen
  oder Bewerbung ruht bis zur Schwelle.
- Falls Jelezov Sessions ab Monat X verlangt: nicht zusagen, sondern auf die GA4-Zahl nach dem
  ersten Testmonat verweisen (wir liefern komplett, nicht geschätzt).

## 3. Konditionen-Kontext (Mail 11240, 27.11. — im Gespräch bestätigen lassen)

- 50 €/validem Lead bzw. 500 €/Auftrag, 30 Tage Cookie = „Standard-Bedingungen. Es gibt kein separates PDF."
- Leadübergabe „aktuell über eine Verlinkung auf unsere eigene Landingpage" ⇒ **keine sensiblen
  Angaben auf unserer Seite** (passt zur datensparsamen Route; kein eigenes Leadformular).
- Redaktionelles Pinterest-Pinning „theoretisch okay".
- Kanäle: 100 % organisch, kein SEM/Brand-Bidding/Incentivierung (so in Sent 1035 zugesagt).

Agenda (wie in Sent 1037 angeboten): (1) Konditionen + Schwelle gegen verifizierte Zahlen abgleichen,
(2) Testfreischaltung falls Schwelle unerreicht, (3) Integration (Link-Übergabe, Attribution via Awin,
Readback 40988 nach Freischaltung).

## 4. Vor dem Termin frisch ziehen (nötige Schritte)

1. GSC: `CLOUDSDK_PYTHON=/opt/homebrew/bin/python3.11 python3 research/gsc_weekly_071226.py`
   (Fenster im Script auf die Terminwoche anpassen; Roh-JSON als Evidenz ablegen).
2. GA4-Sessions: nur mit Betreiber-Google-Sitzung (Preview-Pane) — Tobias kurz vor dem Termin einmalig
   einloggen lassen; ohne Session hierzu **nichts aussagen**.
3. Live-Readback der Site vor dem Termin (Home/Sitemap 200, Artikelzahl, 8 Regionen, 2 Live-Partner)
   als aktuelle Faktenbasis.

## 5. Nicht behaupten (Harte Grenzen)

- Kein Traffic-Minimum, keine Lead-Mengen-Prognose, keine „monatlich 5.000"-Formulierung.
- Kein SEM-/Ads-Versprechen (zugesagt: 100 % organisch).
- Impressions nie als „Besucher/Sessions" bezeichnen.

— Erstellt autonom im Cron-Lauf 07.12.2026 22:xx; Zahlen via Search-Console-API (ADC-Flow, Quota-Projekt
gen-lang-client-0840820042), GA4 bewusst offen markiert.
