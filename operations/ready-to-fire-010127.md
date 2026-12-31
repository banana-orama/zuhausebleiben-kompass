# Ready-to-Fire: 01.01.2027-Einheit (PNOG-Inkrafttreten + MV-RL + KfW-455-B-2027 + §61 SGB V)

Erstellt 2026-12-23 (Cron 14:23). Ausführung: 01.01.2027-Fenster oder nächster 14:23-Lauf danach. Readback #5 (23.12): **Verkündung weiter aus** — Details `research/evidence/pnog-bgbl-readback-231226/notes.md`.

## 1. Readback-Reihenfolge (in diesem Fenster, bevor irgendein Text angefasst wird)

1. **BGBl-Verkündung-Check** (3 Signale + Direktversuch):
   - gii-Gesamtausgabe `https://www.gesetze-im-internet.de/sgb_11/BJNR101500994.html` — Stand-Header (verifizierter Pfad; `index.html` = TOC ohne Header, `BJNR110230994.html` = 404). PNOG-Signal: neue Nr. > 383 oder „Neuordnung der Pflegeversicherung" > 0× oder § 39b vorhanden.
   - Einzelnormen: `__39.html` (Alt: „Verhinderungspflege" → neu: Überbrückungsbetrag), `__39b.html` (neu), `__42a.html` (Streichung), `__45b.html` (Entlastungsbetrag-Neufassung).
   - dco-care-Radar + Websuche; Direktversuch recht.bund.de/bgbl/1/2026/NNN + Xaver (historisch WAF/SPA — negatives Ergebnis dokumentieren, nicht als Beweis werten).
2. **Fallentscheidung:**
   - **Fall A (verkündet, BGBl-Nr./Datum belegt):** Flip-Karte (Abschnitt 2) ausführen, jede Änderung mit Verkündigungs-Beleg + neuem checked_at; danach Abschnitt 4 Gates.
   - **Fall B (weiter ausstehend):** KEINE „in Kraft"-Flips. Nur date-certain Arbeit: §61-Klasse (Abschnitt 3), MV-RL (Abschnitt 4), KfW-455-B-Check (Abschnitt 5). „…tritt am 1. Januar 2027 in Kraft"-Sätze bleiben stehen (Gesetzeswortlaut-Beleg Art. 15, verbatim). Re-Readback täglich im 14:23-Lauf bis Verkündung; erst NACH Verkündung Fall A.
3. **MV-RL (Region Mecklenburg-Vorpommern):** LFI-MV live prüfen (lfi-mv.de; aktueller Stand basierte auf Archive-Snapshot 08.11.2026 + Abruf 27.11.2026). Suchpfade: Nachfolge-/Verlängerungs-Richtlinie 2027, LFI-MV Presse/Startseite.
   - Fall a: Neufassung live → Region-MV-Refresh mit eigenem Ledger + Gates (Region-Muster).
   - Fall b: keine Nachfolge dokumentiert → die vorhandenen Prüfstand-Sätze („…nicht dokumentiert, fragen Sie bei der LFI nach") bleiben; nur Prüfstand-Datum + Abruf-Datum bumpen, kurze „2027-Lage"-Zeile mit neuem Abrufdatum.
4. **§61 SGB V (date-certain, BGBl. 2026 I Nr. 228 bereits 2026 verkündet):** gii `sgb_5/__61.html` am/ab 01.01. — erwartet: neuer § 61 („mindestens jedoch 7,50 Euro und höchstens 15 Euro") ab Inkrafttreten in der gii-Fassung. Dann Abschnitt 3-Zuzahlungs-Klasse durchgehen.

## 2. Flip-Karte PNOG (nur Fall A)

| Datei | Satz (Kurzfassung) | Aktion |
|---|---|---|
| `content-ready/treppenlift-foerderung-ohne-pflegegrad.json` | „…wie sich die Leistungsregeln zum 1. Januar 2027 konkret ändern, beschreiben die pflegebezogenen Ratgeber, **sobald das Gesetz in Kraft getreten ist**." (einzige sobald-Klausel im Korpus) | Ersetzen durch ehrlichen Pointer auf die aktualisierten Pflege-Ratgeber (Überbrückungsbetrag / Verhinderungspflege / Hausnotruf-Kostenübernahme) ohne „sobald"; kein neuer Zahlenbestand nötig. |
| `content-ready/ueberbrueckungsbetrag-pflegekasse.json` (48. Ratgeber, live) | Intro „Ab dem 1. Januar 2027 ersetzt…", FAQ „Die Struktur tritt am 1. Januar 2027 in Kraft…Artikel 15-Zitat", „tritt am 1. Januar 2027 in Kraft…" | Status-Satz erweitern: verkündet am `<Datum>`, BGBl. 2026 I Nr. `<NNN>` (neue Quelle BGBl-PDF) + gii-Neufassung als [Quelle]; Zeitformen anpassen wo Present falsch wäre. Verbatim-Zitat bleibt. |
| `content-ready/verhinderungspflege-tagespflege-ueberblick.json` | Sektion-5-Heading „Was sich zum 1. Januar 2027 ändert – und was heute gilt" + Absätze („treten zum 1. Januar 2027 in Kraft.[12][13][14]") | Heading/„was heute gilt"-Framing am Inkrafttreten anpassen („Seit dem 1. Januar 2027…"); Übergangs-Sätze (Bestandsschutz 30.06.2028, Pflegebegleitung 01.07.2028, §39a 01.01.2028) unverändert — bereits korrekt. |
| `content-ready/hausnotruf-uebernahme-pflegekasse.json` | „Bis zum 31. Dezember 2026 beträgt er bis zu 131 Euro monatlich…" | Historisch korrekt lassen; prüfen, ob noch ein Present-Tense-Satz den 131-€-Monatsstand als aktuelle Regel ausgibt → ggf. Bestandsschutz-/393-Form ergänzen (Quellen [11][12] vorhanden). |
| Gist `ecd0e3e8` (Quelle `operations/gist-verhinderungspflege-151226.md`) | Statuszeile Verkündung | Nach dem Artikel-Flip: „verkündet am `<Datum>`" + Letzte-Prüfung bumpen, raw-Readback. |
| `operations/linkedin-drafts-231226.md` (unpushed `bf07de1`) | PNOG-2027-Draft | Vor Posting gegen Verkündigungs-Readback prüfen (steht im Commit-Vermerk; beim Flip mitziehen). |
| checked_at-Bumps | alle PNOG-Quellen der 3 Artikel | nur mit echtem Abruf am 01.01. (Caption-Daten ehrlich). |

**Nicht anfassen:** Bestandsschutz-Sätze (§ 144 Abs. 8 / § 142b-Quotes, 30.06.2028) in allen 3 PNOG-Artikeln — verbatim belegt, korrekt.

## 3. §61-Zuzahlungs-Klasse (date-certain, auch Fall B durchführen)

gii-Neufassung checken, dann Zeitform je Satz prüfen („Ab dem 1. Januar 2027: …"-Formen bleiben wahr; nur ausschreiben, wo ein Present-Claim falsch klingt; Zahlen 7,50/15 unverändert):

- `hilfsmittel-dusch-wc-uebernahme.json` (3 Prosa-/FAQ-Sätze + Tabellenzelle „(ab 2027: 7,50 €/15 €)")
- `wc-hoeher-setzen.json` (NEU 28.12: Zuzahlungs-Sätze in Intro, Sektion 4, Tabelle Sektion 6 und FAQ 4 tragen die § 61-Satz-1-Beträge 10 %/min. 5 €/max. 10 € — beim Flip auf die BGBl-Neufassung 7,50/15 umstellen, dann gii `__61.html`-Readback; Ledger `research/wc-281226-ledger.json`)
- `rollator-versicherung-haftpflicht.json` („Dann betragen Zuzahlungen…treten am 1. Januar 2027 in Kraft")
- `rollator-auswahl-passform-kosten.json`, `hilfsmittel-pflegekasse-uebernahme.json`, `hausnotruf-schluesselhinterlegung.json`, `treppenlift-foerderung-ohne-pflegegrad.json` (je §61-Zuzahlungs-Zeilen)
- Quelle neu verifizieren: `recht.bund.de/bgbl/1/2026/228` (Art. 1 Nr. 23, Art. 8 Abs. 2) + gii `__61.html`.

## 4. MV-RL-Refresh (siehe 1.3) — Datei: `data/region-mecklenburg-vorpommern.json`

Betroffene Sätze: Geltungsjahr-FAQ („tritt … am 31. Dezember 2026 außer Kraft"), „Was gilt nach dem 31.12.2026?"-FAQ, Quelle (LFI-MV via Archive-Snapshot). Bei Fall b: KEINE neuen Zahlen erfinden — nur Prüfstand/Datierung aktualisieren.

## 5. KfW-455-B-2027-Check

**25.12-Signal (Readback #6-Fenster, Beleg `research/evidence/pnog-bgbl-readback-251226/notes.md`): Fall a BESTÄTIGT** — KfW-Programmseite verbatim: „Antragstellung ist auch in 2027 wieder möglich … Im Rahmen der Aufstellung des Bundeshaushalts 2027 wurden wieder Bundesmittel für das Programm bereitgestellt." **Konkrete 2027-Konditionen (Beträge/„4.000 €/WE") sind NOCH NICHT auf der Seite** → beim Sweep erst Konditionen-Seite/Merkblatt live prüfen; fehlen Beträge, nur Stopp-Sätze gegen die belegte Wiederöffnungs-Aussage tauschen und Mengen offen lassen (kein „bis zu 4.000 €/WE" ohne Live-Beleg). Gist `e74e6705` beim Sweep mitziehen.

KfW-Programmseite live (UTF-8; **erst `html.unescape`, dann U+00AD-Strip** — `&shy;`-Entity-Trap dokumentiert; needles auf gereinigtem Text; Differenz zur Seite diffen statt Needle-Abwesenheit als Beweis).

- **Fall a (2027-Tranche offen):** Sweep über **18 Dateien** mit 455-B-Claims — `data/content.json` (6), Region-Dateien: baden-wuerttemberg/bayern/brandenburg/hamburg/hessen/mecklenburg-vorpommern/niedersachsen/nrw/saarland/sachsen; Ratgeber: bad-umbau-barrierefrei, badumbau-kosten (Stopp×3), bodengleiche-dusche-altbau, treppenlift-mieten-oder-kaufen (Stopp×2), treppenlift-zuschuss, wanne-zur-dusche, wohnumfeldverbesserung-beantragen. Alle „wieder möglich"-/Stopp-Sätze ersetzen durch die aktuellen 2027-Konditionen mit neuem Ledger; ggf. „bis zu 4.000 €/WE"-Werte nur aus der Live-Seite. + Gist `e74e6705` (`operations/kfw455-gist-141226.md`).
- **Fall b (Stopp fort):** Stopp-Sätze bleiben; Prüfdatum bumpen, „2027-Lage"-Satz nur mit Live-Wortlaut.

## 6. Gates (je geändertem Artikel) + Delivery

- npm test EXIT 0 (inkl. llms-full Dauer-Gate + `--check`, Partner A–F, titles, cross_links)
- per-Artikel Content-Gate: JSON-vs-HTML-Vollständigkeit, neue/entfernte Needles, **Absenzen der Alt-Wortlaute** („sobald das Gesetz", alte Stopp-Form bei Fall a), checked_at, robots/canonical
- Mobile 390 px je geändertem Artikel (Assets auf lokale dist routen), Vision bei Layout-Änderungen
- Nach Betreiber-Push: CI-Wait mit SHA-Assertion, Live-Readback auf der öffentlichen URL, IndexNow je geänderter URL + Homepage (Script-Muster `research/indexnow_stapel_231226.py`)
- **Push bleibt Betreiber-Ask** (cron_mode deny); Commits lokal, nie dist, nur eigene Dateien stagen.

## 7. Status

- 23.12: Plan gebaut, Readback #5 abgeschlossen, Flip-Karte verifiziert (1 sobald-Klausel gesamt, Bestandsschutz korrekt in 3/3, 18 Dateien im 455-B-Sweep, 6 Dateien im §61-Klassen-Check, 1 Datei MV-RL).
- 25.12: Readback #6 — Verkündung **weiter aus (Fall B)**; KfW-Signal: **Fall a** („Antragstellung ist auch in 2027 wieder möglich", verbatim), konkrete Konditionen/Beträge noch nicht live → beim Sweep nur belegte Aussagen, keine Mengen ohne Live-Beleg.
- 31.12 (Readback #10): **FALL A — verkündet BGBl. 2026 I Nr. 438 vom 30.12.2026** (Gesetz vom 22.12.2026). Primärbeleg fertig: `research/evidence/pnog-bgbl-readback-311226/` (Regelungstext-PDF md5 98e2918ba964 mit Verbatim-Kopf + ELI + DIP „Verkündet"; VO.html = WAF-reset). **gii hinkt** (§ 39b = 404, Header-Hinweis „Nr. 438 textlich nachgewiesen, dokumentarisch noch nicht abschließend bearbeitet") → Fall-A-Beleg = BGBl-PDF, „gii-Neufassung"-Checks werden zur Nachreibe (wenn die Hinweis-Zeilen verschwinden: §§ 39/39b/45b gegen Artikel re-verifizieren). Kernbeträge verbatim geprüft (3 539; VP-Anteile PG 2→1 100 / 3→1 650 / 4→2 375 / 5→3 000; § 42a-Streichung; „30. Juni 2028" 12×; Pflegegeld-Schritte 356/999; Tagespflege-Werte NICHT im Regelungstext; „131" 0× → Entlastungsbetrag-131 weiter KOMPAKT-/BAnz-Attribution). **Artikel tragen die PG-2–5-Zuordnung bereits korrekt — Flip morgen ohne Zahlenkorrektur.** § 61 heute noch Alt-Stand (5/10 €); MV-RL Fall b stabil (RL-PDF byte-identisch 45.863 B); KfW-Beträge weiter 0×. NEU-Trigger: BGBl. I Nr. 433 (Art. 8, 21.12.2026) identifizieren beim nächsten SGB-XI-Refresh.
- Offen vor Ausführung: nichts — Einheit ist startklar für das 01.01.-Fenster (oder erster Lauf danach).
