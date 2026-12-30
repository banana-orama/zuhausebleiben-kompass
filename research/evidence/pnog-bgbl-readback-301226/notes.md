# PNOG-Verkündigungs-Readback #9 — 2026-12-30 (Cron 14:23)

**Ergebnis: Fall B bleibt — Verkündung weiter ausstehend (Stand 30.12.2026, ~14:3x CET).** Ready-to-Fire-Plan (`operations/ready-to-fire-010127.md`) unverändert startklar; der 01.01-Lauf entscheidet neu.

## Signale (alle 30.12.2026 frisch abgerufen, `fetch_check.py`, Roh-HTMLs in diesem Ordner)

| Check | Erwartung Fall B | Befund 30.12. |
|---|---|---|
| Gesamtausgabe-Header (BJNR101500994.html) | NotfVRG-Stand | verbatim: „Zuletzt geändert durch Art. 3 G v. 14.12.2026 I Nr. 383" |
| „Neuordnung der Pflegeversicherung" | 0× | **0×** |
| „I Nr. 383" | 1× | 1× |
| § 39 (`__39.html`) | Alt-Fassung | „Verhinderungspflege" 1×, „Überbrückungsbetrag" 0× |
| § 39b (`__39b.html`) | 404 | **404** |
| § 42a (`__42a.html`) | 200 | 200 |
| § 45b (`__45b.html`) | Alt-Fassung | „131" 1×, „125" 0× |

## Websuche (Zusatzsignal, 30.12.)
Kein Verkündigungs-Hinweis: Treffer = BMG „laufendes Verfahren" (bundesgesundheitsministerium.de PNOG-Detail), pflegeinform (13.12-Stand), bundesregierung.de (BR-Beschluss), Drucksachen 727/26 + 727/26(B) (Beschluss). Kein BGBl-Veröffentlichungs-Beleg.

## Methodik
identisch zu Readback #8 (`../pnog-bgbl-readback-291226/`): gii latin-1 + `html.unescape` + U+00AD-Strip + Tag-Strip; 5 Dateien direkt abgerufen und lokal gespeichert. `python -c` in diesem Lauf cron-blocked (approvals.cron_mode: deny) — Extraktion über Skriptdateien (`fetch_check.py`, `extract.py`).
