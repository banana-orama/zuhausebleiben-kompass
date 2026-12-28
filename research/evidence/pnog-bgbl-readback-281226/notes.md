# PNOG-Verkündigungs-Readback #7 — 2026-12-28, 14:4x CET

**Ergebnis: Fall B bleibt — Verkündung weiterhin ausstehend.** Kein in-Kraft-Flip; 01.01.2027-Plan (`operations/ready-to-fire-010127.md`) unverändert startklar.

## gii-Live-Readback (Abruf 14:4x CET, Roh-HTMLs in diesem Verzeichnis)

| Prüfpunkt | Erwartung (Alt/Fall B) | Befund 28.12. |
|---|---|---|
| Gesamtausgabe `BJNR101500994.html` Header | „Zuletzt geändert durch Art. 3 G v. 14.12.2026 I Nr. 383" (NotfVRG) | **identisch** (Art. 3 G v. 14.12.2026 I Nr. 383) |
| „Neuordnung der Pflegeversicherung" (PNOG-Titel) | 0× | **0×** |
| „I Nr. 383" | ≥1× | 2× |
| §39 (`__39.html`) | Alt-Fassung: „Verhinderungspflege" | **1×**, „Überbrückungsbetrag" **0×**, 3.539 **0×** |
| §39b (`__39b.html`) | 404 (existiert nicht) | **404** |
| §42a | 200 | 200 (2.340 chars, unverändert geprüft) |
| §45b | Alt-Fassung: Entlastungsbetrag + „131" | Entlastungsbetrag 8×, „131" 1× |

## Websuche (28.12.2026)
- DCO-Care Fahrplan: „vom Bundestag am 11.12.2026 beschlossen, vom Bundesrat am 18.12.2026 gebilligt, Inkrafttreten überwiegend zum 1.1.2027" — kein Verkündigungs-Hinweis.
- bundesregierung.de: „Im Bundesrat beschlossen" — Beschluss-Stand.
- bundestag.de Textarchiv (11.12.) + Ärzteblatt (11.12.): Beschluss-Stand.
- Kein BGBl.-Verkündigungs-Beleg in Top-6.

## Methodik
gii-Gesamtausgabe-URL mit Stand-Header (`/sgb_11/BJNR101500994.html`); Roh-HTML cp1252-dekodiert, Entities entpackt, Tags gestrippt, Whitespace kollabiert; Needle-Counts auf dem bereinigten Text. Skript-Logik identisch zum #6 (`../pnog-bgbl-readback-251226/check.py`). Websuche via Hermes web_search (Top-6 Sichtung).

## Nächste gebuchte Schritte
- Nächster Readback: **01.01.2027** laut Ready-to-Fire-Plan (dort Readback-Reihenfolge BGBl → Fall A/B → MV-RL → KfW-455-B → §61). Der KfW-455-B-Teil des Plans wurde durch Commit `7bcf2ff` (28.12.) bereits vorweggenommen (Fall-a-Signal seit 25.12 belegt, 15 Prosa-Korrekturen live-gegatet).
- Gist e74e6705 (KfW-455-B-Tracker) trägt zuletzt Prüfung 14.12. → Handover an die 01.01-Einheit laut `research/foerderstatus.md`.
