# EStRG-2027-Status-Check + PNOG-Beschluss-DS (21.12.2026, Cron 14:23)

## 1) EStRG-2027 (treppenlift-steuerlich-absetzen): BT-Lesungs-Trigger gezogen — NICHT beschlossen

- DIP-v1-API tot: `dip.bundestag.de/api/v1/*` liefert nur die SPA-Shell (`dip_vorgang_338787_211226.json` = HTML); `search.dip.bundestag.de/api/v1/vorgang/338787` = 401 „An API key is required" — auch mit dem öffentlich in dip-config.js eingebetteten portalApiKey (`dip_vorgang_338787_211226_v2.json`). Ersatzroute: Plenarprotokolle + Presse.
- Plenarprotokolle 21/116–119 (dserver.bundestag.de/btp/21/2111x.pdf, alle HTTP 200): 116. Sitzung = 11.12. (PNOG-Beschluss), 117. = Mi 16.12., 119. = Fr 18.12.2026. `Einkommensteuerreformgesetz` als Beratungspunkt **0×** in allen vier PPs; einzige Treffer = Debattenprosa (117: „…nämlich zur Einkommensteuerreform inklusive Kinder-… Aber die Koalition hat das nicht gebacken bekommen"; 119: „Die Einkommensteuerreform lässt auf sich warten."). **PP 21120 = 404 → die 119. Sitzung war das letzte Plenum des Jahres 2026.**
- Presse: tagesschau.de 15.12.2026 (heute verbatim abgerufen, `tagesschau_vertagung_211226.html`: „Die geplante Einkommensteuerreform wird nach Angaben aus der Union aller Wahrscheinlichkeit nach nicht mehr in diesem Jahr beschlossen." — dos Santos-Wintz); aktiencheck 20.12./poppress 21.12. konsistent („frühestens Ende Januar 2027").
- gii heute frisch: § 35a (`gii_estg_35a_211226.html`): „20 Prozent" ×3, „1 200" ×1; Absenzen „15 Prozent"/„900 Euro" 0×. § 33 (`gii_estg_33_211226.html`): „Außergewöhnliche Belastung" ×1, „zumutbare Belastung" ×3. → Artikel-Werte für 2026 unverändert korrekt.
- Artikel-Edit: Status-Paragraph um Sitzungswoche-Satz erweitert („Auch in der letzten Sitzungswoche des Jahres … [9][10]"), 4 Stand-Daten 16.→21.12. (Status, Grenzen-Bullet, FAQ, Caption, Transparenz), [2] § 33 checked_at → 21.12, neue Quellen [9] Plenarprotokoll 119. Sitzung + [10] tagesschau.
- Gates: `verify_steuer_estrg2027_161226.py` aktualisiert (Same-Commit: 11 Needles inkl. Sitzungswoche-Satz, 10 Quellen = 6 @16.12 + 4 @21.12, Sups [5]–[10]) → **ALL PASS**; `check_mobile_steuer_estrg_161226.mjs` Pin 8→10 → **MOBILE PASS** (0 px Overflow); `verify_pnog_flip_181226b.py` nach Pin-Update (siehe 2) → **34/0**; **npm test EXIT 0**.

## 2) PNOG-Beschluss-DS 727/26(B) jetzt live (gebuchte „sobald publiziert"-Einheit)

- `dserver.bundestag.de/brd/2026/0727-26B.pdf` = HTTP 200 (2,9 MB) — der 18.12.-Run hatte dafür 404. Verbatim: „Der Bundesrat hat in seiner 1071. Sitzung am 18. Dezember 2026 beschlossen, zu dem vom Deutschen Bundestag am 11. Dezember 2026 verabschiedeten Gesetz einen Antrag gemäß Artikel 77 Absatz 2 des Grundgesetzes nicht zu stellen." + Entschließung (`ds_727-26B_beschluss_layout.txt`). Eingangsdokument `ds_727-26_gesetzesbeschluss_layout.txt` ebenfalls live (Gesetzesbeschluss des BT, 11.12.26: „116. Sitzung … Drucksachen 21/8869, 21/9361 … Fristablauf: 01.01.27").
- Content: verhinderungspflege-tagespflege [13] — URL vom bundesrat.de-drs-Viewer auf die direkte PDF umgestellt, checked_at 21.12, Titel präzisiert; treppenlift-foerderung-ohne-pflegegrad — Quelle [31] neu + Sup am „Drei Sachstände"-Satz.
- Flip-Gate hatte 3 stale Pins (A1-Wortwahl der Vor-Correction-Fassung „… dem Gesetz … zugestimmt" aus dem Flip 18.12., bevor 7626a04 den Beschluss-Wortlaut nach der (B)-DS präzisierte) → auf aktuelle Fassung umgezogen → **34 PASS, 0 FAIL**.

## 3) PNOG-Verkündung: BGBl noch ausstehend

- dco-care.de/wissen/pnog-radar (Abruf 21.12.): „vom Bundesrat am 18.12.2026 gebilligt – **Verkündung steht aus**". Die 01.01.2027-Einheit (BGBl-/Verkündigungs-Check, gii-Neufassung §§ 39/39b/45b, MV-RL-Refresh) bleibt unverändert gebucht.

## 4) Mailbox + Boundary-Selbstaudit

- Portal-INBOX (anfragen@zuhausebleiben-kompass.de): leer. work-INBOX: nichts Neues seit 18.12 (Top 11830 Marcos Souza — am 18.12. bereits beantwortet). Kein Jelezov/Awin/Malteser/Aroundhome-Rückläufer, keine DSN.
- Sent-Selbstaudit (Personal-Zeit-Boundary): neueste datierte Portal-Sent-Mail 1034 (27.11.); die 1970-datierten 1035–1037 (Lifta-Thread inkl. „Telefonat im Januar: gerne") liegen alle vor dem 18.12.2026-Boundary; **kein Versand aus dem Portal-Account nach dem 18.12.** → kein neuer Verstoß.

## Nicht committed (Rohdaten)

PP-PDFs 21116–21119, ds_727-26B_211226.pdf / ds_727-26_gesetzesbeschluss.pdf (je ~3 MB), tagesschau-Roh-HTML ausgenommen aus dem Commit. (Hinweis: APFS case-insensitiv — 26b/26B-Doppelnamen kollidieren lokal, deshalb entflechte Dateinamen `ds_727-26B_beschluss_layout.txt` + `ds_727-26_gesetzesbeschluss_layout.txt`.)
