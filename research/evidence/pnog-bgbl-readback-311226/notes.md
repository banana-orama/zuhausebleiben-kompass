# PNOG-Verkündigungs-Readback #10 — 31.12.2026 (Cron 14:23): FALL A eingetreten

## Ergebnis

**Das Pflegeneuordnungsgesetz ist verkündet: BGBl. 2026 I Nr. 438 vom 30.12.2026** (Gesetz vom 22.12.2026). Der Ready-to-Fire-Plan (`operations/ready-to-fire-010127.md`) geht damit im 01.01.-Lauf in **Fall A** — Flip-Karte Abschnitt 2 ausführen. Dieses Verzeichnis liefert die Primärevidenz; der Flip morgen ist reine Edit-Arbeit.

## Primärbeleg (dieses Verzeichnis)

- `bgbl_438_regelungstext.pdf` — **Regelungstext-PDF von recht.bund.de** (598.824 B, md5 `98e2918ba964`, abgerufen 31.12. 14:2x CET, URL `https://recht.bund.de/bgbl/1/2026/438/regelungstext.pdf?__blob=publicationFile&v=1`). Kopf verbatim:
  - „Bundesgesetzblatt Teil I · 2026 · Ausgegeben zu Bonn am **30. Dezember 2026** · Nr. 438"
  - „Gesetz zur Neuordnung der Pflegeversicherung (Pflegeneuordnungsgesetz)"
  - „Vom **22. Dezember 2026**"
  - „…das zuletzt durch Artikel 8 des Gesetzes vom 21. Dezember 2026 (BGBl. 2026 I Nr. 433) geändert worden ist…" (= erklärt den gii-Header-Hinweis Nr. 433)
- `bgbl_438_eli.html` — ELI-Seite `https://recht.bund.de/eli/bund/BGBl_1/2026/438` (200).
- `bgbl_438_text.txt` — pdftotext `-layout`-Abzug (Needle-Basis).
- `bgbl_438_vo.html` — **nicht geliefert**: VO.html gab Connection-reset (WAF-Muster wie dokumentiert; PDF+ELI reichen als Primärbeleg).
- `readback.py` + `readback_output.txt` — gii-/§61-/MV-RL-/KfW-Readback desselben Laufs.

## Kernbeträge verbatim gegen den verkündeten Regelungstext (Flip-Basis)

| Claim | Needle im Regelungstext | Befund |
|---|---|---|
| Überbrückungsbetrag Gesamtleistungsbetrag | „Der Überbrückungsbetrag umfasst je Kalenderjahr einen Gesamtleistungsbetrag in Höhe von bis zu **3 539** Euro." | 1× ✓ |
| VP-Anteile | „1. für Pflegebedürftige des Pflegegrades **2** ein Betrag bis zu **1 100** Euro, 2. … PG **3** … **1 650** Euro, 3. … PG **4** … **2 375** Euro, 4. … PG **5** … **3 000** Euro." | 1× je ✓ |
| § 42a-Streichung | „Die Angabe zu § 42a wird gestrichen." | ✓ (Inhaltsübersicht; „42a" 3× gesamt) |
| Bestandsschutz | „**30. Juni 2028**" | 12× ✓ |
| Pflegegeld-Schritt 2028 | „356" 1×, „999" 1× (Schritte Art. 2 Nr. 6a; DIP: Inkrafttreten 01.01.2028 für Art. 2 Nr. 1, 6a, 9–12, Art. 4 Nr. 1–3, Art. 6 Nr. 4–5, Art. 8) | ✓ |
| Tagespflege-Höchstbeträge | „2 085"/„1 357" 0× — im Regelungstext nicht enthalten (§ 41 unverändert; Werte stehen in der BAnz-Vergleichstabelle, nicht im PNOG) | erwartungskonform |
| Entlastungsbetrag 131 € | „131" **0×** — der 131-€-Betrag steht nicht im Regelungstext (Entlastungsbetrag 5×; absoluter Wert bleibt BAnz-/Bek.-Beleg) | für Flip-Formulierungen beachten: 131-€-Claim nicht als PNOG-Regelungstext-Zitat belegen |

**Zuordnungs-Check gegen unsere Artikel (kein Defekt):** `ueberbrueckungsbetrag-pflegekasse.json` + `verhinderungspflege-tagespflege-ueberblick.json` tragen exakt die verkündete Zuordnung (1.100=PG 2 … 3.000=PG 5) — verbatim-Kontexte in der Batch-Notiz. Der Flip morgen braucht **keine** Zahlenkorrektur, nur Zeitformen/Verkündigungs-Status.

## Websuche-Korroboration (Sekundär; abgerufen 31.12. 14:2x)

- DIP-Vorgang `https://dip.bundestag.de/vorgang/g/340168`: „Beratungsstand: **Verkündet**", „Verkündung: Gesetz vom 22.12.2026 – BGBl. I 2026, **Nr. 438 vom 30.12.2026**", Inkrafttreten 01.01.2027 (+ 01.01.2028-Liste).
- `recht.bund.de/bgbl/1/2026/438/VO.html`-Snippet: „Ausgegeben zu Bonn am 30. Dezember 2026 … Nr. 438 … Pflegeneuordnungsgesetz … Vom 22. Dezember 2026".
- pflegewissen-zuhause.de + pflege-dschungel.de (30.12.): Verkündung BGBl. 2026 I Nr. 438, Kette BT 11.12. → BR 18.12. → Ausfertigung 22.12. → Verkündung 30.12.

## gii-Status (B-Bild dieses Laufs — dokumentarisch noch nicht abschließend)

gii-SGB-XI-Gesamtausgabe-Header (verbatim): „Zuletzt geändert durch Art. 3 G v. 14.12.2026 I Nr. 383 · Hinweis: Änderung durch Art. 8 G v. 21.12.2026 I Nr. 433 textlich nachgewiesen, dokumentarisch noch nicht abschließend bearbeitet · Änderung durch Art. 1 G v. 22.12.2026 I Nr. 438 textlich nachgewiesen, dokumentarisch noch nicht abschließend bearbeitet · Änderung durch Art. 2 … mWv 1.7.2027 u. 1.1.2028 noch nicht berücksichtigt · Änderung durch Art. 3 … mWv 1.1.2029 noch nicht berücksichtigt".
→ **§ 39b = 404, § 39 = Alt-Fassung („Verhinderungspflege" 1×), § 45b = „131" 1×, „Neuordnung der Pflegeversicherung" 0×** — gii hinkt der Verkündung hinterher. **Fall-A-Beleg = BGBl-PDF (Primärquelle), NICHT gii.** Der geplante „gii-Neufassung"-Schritt entfällt bzw. wird zum Nachreibe-Trigger (gii-Konsolidierung erst bei abschließender Bearbeitung; dann §§ 39/39b/45b gegen Artikel re-verifizieren).

## § 61 SGB V (B-Sektion des Readbacks)

`sgb_5/__61.html` heute (31.12.): Alt-Stand — „mindestens jedoch 5 Euro" 1×, „höchstens 10 Euro" 1×, 7,50/15 0×. Erwartungsgemäß: Flip-Trigger = gii-Umschaltung am/ab 01.01., Check morgen im selben Lauf wie der Ready-to-Fire-Teil 3.

## MV-RL / KfW (Vorlauf-C/D)

- LFI-MV Produktseite 200 (24.472 B), RL-PDF 200 (**45.863 B — byte-identisch zu 29.12/30.12**), kein Nachfolger-Signal („2027" 0× auf der Seite) → Fall b stabil; Bump morgen mit den frischen Direktabrufen + checked_at.
- KfW-455-B: „wieder möglich" 1×, „in 2027" 1×, „erst im Verlauf des Jahres 2027" 1×, Beträge („4.000"/„Wohneinheit"/„Haushaltsmittel") weiterhin 0× → Sweep morgen an „nur belegte Aussagen" gebunden, Mengen offen lassen.

## Folgetrigger aus diesem Readback

1. **01.01.-Lauf: Ready-to-Fire in Fall A** — Flip-Karte Abschnitt 2 (BGBl-Beleg = dieses Verzeichnis, checked_at 31.12./01.01. ehrlich je echtem Abruf), §61-Check, MV-RL-Bump, KfW-Sweep (nur belegte Aussagen), Gates + Push (Betreiber) + CI/Live-Readback/IndexNow.
2. **gii-Konsolidierungs-Nachreibe** (wenn „dokumentarisch noch nicht abschließend bearbeitet" verschwindet): §§ 39/39b/45b-Auszüge gegen Artikel re-verifizieren — der Dauersatz „Portal-Echo lag" gilt hier in umgekehrter Richtung: wir zitieren BGBl, gii braucht Zeit.
3. **BGBl. 2026 I Nr. 433 (Art. 8, 21.12.2026)** = SGB-XI-Änderung VOR PNOG, Inhalt noch unidentifiziert (nur als „zuletzt geändert durch" referenziert). Beim nächsten SGB-XI-Content-Refresh identifizieren (buzer.de-Änderungsliste oder BGBl-Nr. 433-Regelungstext) und mit unseren Claims screenen.
4. Entlastungsbetrag-131-€-Claims weiter nur mit KOMPAKT-/BAnz-Attribution führen (131 steht nicht im Regelungstext).
