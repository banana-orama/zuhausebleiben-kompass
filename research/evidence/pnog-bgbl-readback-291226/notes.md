# PNOG-Verkündigungs-Readback #8 — 2026-12-29, 14:2x–14:3x CET

**Ergebnis: Fall B bleibt — Verkündung weiterhin ausstehend.** Kein in-Kraft-Flip; 01.01.2027-Plan (`operations/ready-to-fire-010127.md`) unverändert startklar. Einheit vollständig read-only.

## gii-Live-Readback (Abruf 29.12., Roh-HTMLs + `fetch_check.py` in diesem Verzeichnis)

| Prüfpunkt | Erwartung (Alt/Fall B) | Befund 29.12. |
|---|---|---|
| Gesamtausgabe `BJNR101500994.html` Header | „Zuletzt geändert durch Art. 3 G v. 14.12.2026 I Nr. 383" (NotfVRG) | **identisch** (Voll-Header aus rohem HTML extrahiert) |
| „Neuordnung der Pflegeversicherung" (PNOG-Titel) | 0× | **0×** |
| „I Nr. 383" | ≥1× | 2× |
| §39 (`__39.html`) | Alt-Fassung: „Verhinderungspflege" | **1×**, „Überbrückungsbetrag" **0×**, 3.539 **0×** |
| §39b (`__39b.html`) | 404 (existiert nicht) | **404** |
| §42a | 200 | 200 (2.340 chars, unverändert) |
| §45b | Alt-Fassung: Entlastungsbetrag + „131" | Entlastungsbetrag 8×, „131" 1× |

## Websuche (29.12.2026, Hermes web_search Top-6)
- dco-care Radar (letzte Änderung „2 days ago" = 27.12.): „…kann nun ausgefertigt und im Bundesgesetzblatt verkündet werden; es tritt zum überwiegenden Teil am 1. Januar 2027 in Kraft" — Beschluss-Stand, kein Verkündigungs-Beleg.
- BMG-Seite, pflegeinform (13.12.), bundesregierung.de, BT-DS 727/26 + 727/26(B): alles Beschluss-Stand.
- Kein BGBl.-Verkündigungs-Beleg in Top-6.

## Methodik
`fetch_check.py` (urllib, UA-Header) → Roh-HTMLs in diesem Verzeichnis; Reinigung latin-1 → `html.unescape` → U+00AD-Strip → Tag-Strip → Whitespace-Kollaps; Needle-Counts auf dem bereinigten Text. Logik identisch zu #6/#7; Header diesmal aus dem Roh-HTML extrahiert statt aus dem [^.(]*-Regex (der bei „Art." abbricht).

## Nächste gebuchte Schritte
- **01.01.2027: Ready-to-Fire-Plan ausführen** (Readback-Reihenfolge BGBl → Fall A/B → MV-RL → KfW-455-B → §61). Bei Fall A: Flip-Karte aus Abschnitt 2 des Plans; bei Fall B: §61-Klasse + MV-RL + KfW-Sweep.
- Dieser Vorlauf ist durch den MV-RL-/KfW-Vorcheck (`../mvrl-kfw-vorcheck-291226/notes.md`) beschleunigt: MV-RL = Fall b mit Direktabrufen verifiziert; KfW = Fall a ohne Beträge bestätigt.
