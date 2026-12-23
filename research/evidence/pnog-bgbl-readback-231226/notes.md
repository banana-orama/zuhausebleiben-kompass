# PNOG-Verkündungs-Readback #5 (23.12.2026, Cron 14:23)

## Ergebnis: Verkündung weiter ausstehend — drei konsistente Signale

1. **gii SGB XI Gesamtausgabe** (`https://www.gesetze-im-internet.de/sgb_11/BJNR101500994.html`, Abruf 23.12., 1.170.385 B, HTTP 200):
   Stand-Header verbatim „Stand: Zuletzt geändert durch Art. 3 G v. 14.12.2026 I Nr. 383" (= NotfVRG, identisch zu Readback #4 vom 22.12.).
   „Neuordnung der Pflegeversicherung" **0×** im Text, „§ 39b" **absent** (kein PNOG-Eintrag).
2. **gii § 39 Einzelnorm** (`__39.html`): trägt live die **Alt-Fassung „Verhinderungspflege"** (§ 42a-Verweise intakt, Fußnote BAnz-Bek. 14.11.2024) — PNOG-Neuordnung (§ 39 Überbrückungsbetrag / § 39b VP / § 42a entfällt) nicht eingearbeitet.
3. **Websuche** (23.12.): keine BGBl-Veröffentlichung auffindbar; BMG „Laufendes Verfahren 18.12.2026"; pflegewissen-zuhause + wissens-wunderland weiter „Verkündung steht aus".

## URL-Fix für den 01.01.2027-Readback (wichtig — 22.12-Notes nannten den Pfad nicht)

- `https://www.gesetze-im-internet.de/sgb_11/BJNR101500994.html` = **Gesamtausgabe mit Stand-Header** („Zuletzt geändert durch …") ← der verifizierte Readback-Punkt.
- `/sgb_11/index.html` = TOC **ohne** Stand-Header (64 KB, kein „Stand"/„geändert"/„2026" im Text).
- `/sgb_11/BJNR110230994.html` = **404** (236 B). Act-ID von SGB XI = BJNR101500994 (BGBl. I S. 1014).
- Einzelnormen: `/sgb_11/__39.html` (Alt-Verhinderungspflege, Abruf 23.12. bestätigt), `__39b.html`/`__42a.html`/`__45b.html` beim Flip mitprüfen.
- PNOG-Signal im Header: Stand-Zeile zeigt ein **G v. X.12.2026 I Nr. NNN mit NNN > 383** (oder gii trägt Neufassung/„Neuordnung der Pflegeversicherung").

## Ablageort 01.01.

Ausführung nach `operations/ready-to-fire-010127.md` (Fall A/B-Entscheidung, Flip-Karte, Gates). NotfVRG-Abschluss: erledigt 22.12, kein Content-Touch.
