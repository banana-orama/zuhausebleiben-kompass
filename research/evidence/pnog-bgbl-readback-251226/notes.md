# PNOG-Verkündigungs-Readback #6 + KfW-455-B-Signal — 25.12.2026 (Cron 14:23)

## PNOG-Verkündung: FURTHER AUSSTEHEND (Fall B bleibt)

Abruf 25.12.2026 ~14:25 CET. Quellen (lokale Kopien in diesem Verzeichnis):

- gii Gesamtausgabe SGB XI (`gii_sgb11_gesamtausgabe.html`, 1.170.385 B): „Neuordnung der Pflegeversicherung" **0×**; Header „Zuletzt geändert durch Art. …" (konkret wie Readback #5: Art. 3 G v. 14.12.2026 I Nr. 383 = NotfVRG) — **keine neue BGBl-Nr. > 383**.
- gii `__39.html`: „Verhinderungspflege" **1×**, Überbrückungsbetrag **0×** → Alt-Fassung live.
- gii `__39b.html`: **404 Not Found** (236 B) → § 39b existiert nicht → **nicht verkündet**.
- gii `__42a.html`: Seite vorhanden (2.340 B) → § 42a noch nicht gestrichen.
- gii `__45b.html`: Entlastungsbetrag 8×, „131" 1× → Alt-Fassung.
- Websuche (25.12): nur Beschluss-DS 727/26 (+ (B)-Fassung) und BMG-PM vom 11.12. — kein Verkündigungs-Hinweis. dco-care-Radar hier nicht abgerufen (Signalkonjunktur identisch, gii ist das stärkere Signal).

Methodik wie #5: latin-1 + `html.unescape` + Tag-Strip + Whitespace-Collapse (`check.py`). Konsequenz: **keine „in-Kraft"-Flips**, Ready-to-Fire-Plan (`operations/ready-to-fire-010127.md`) unverändert startklar; Re-Readback täglich im 14:23-Lauf bis Verkündung.

## KfW 455 (Altersgerecht Umbauen / Barrierereduzierung): FALL-a-SIGNAL — 2027 wieder möglich

Abruf 25.12.2026 ~14:2x CET, `https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestandsimmobilie/Förderprodukte/Altersgerecht-Umbauen-Investitionszuschuss-(455)/` (lokale Kopie `kfw_455_251226.html`, 118 kB; UTF-8, `html.unescape` VOR U+00AD-Strip — Skill-Trap).

Verbatim (bereinigter Text):

> „Das Wichtigste in Kürze  Diesen Zuschuss können Sie nicht mehr beantragen. Zuschussempfängerinnen und -empfänger finden hier weiterhin die wichtigen Infos, Dokumente und Formulare. Antragstellung ist auch in 2027 wieder möglich  In 2027 können Sie als privater Eigentümer, Mieter oder Vermieter wieder Zuschüsse für Maßnahmen zur Barrierereduzierung an Wohngebäuden bei der KfW beantragen. Im Rahmen der Aufstellung des Bundeshaushalts 2027 wurden wieder Bundesmittel für das Programm bereitgestellt."

Bedeutung:

1. **Fall a bestätigt** (Sweep-Liste im Ready-to-Fire-Plan bleibt gültig): Antragstellung 2027 wieder offen — die Stopp-Sätze in den 18 Sweep-Dateien werden damit ab 01.01.2027 sachlich falsch.
2. **ABER: konkrete 2027-Konditionen noch nicht auf der Seite** (kein „Haushaltsmittel"-Zähler, keine Beträge/„4.000 €/WE" im bereinigten Text). Die Seite trägt aktuell nur die Wiederöffnungs-Aussage. Beim 01.01.-Sweep: erst Konditionen-Seite/Merkblatt 455-B live prüfen; **falls Beträge dort nicht belegt sind, nur die Stopp-Sätze gegen die belegte Wiederöffnungs-Aussage tauschen und Beträge offen lassen** (kein „bis zu 4.000 €/WE" ohne Live-Beleg).
3. Gist `e74e6705` (kfw455-gist-141226.md): beim Sweep mitziehen (Wiederöffnung + Konditionen-Stand).

## Governance

- Mailbox-Routine 14:23: work-INBOX Top 11830 (18.12, beantwortet) — nichts Neues; outreach-INBOX Top DSN 92/91; Sent: work endet 3666 (18.12), outreach endet 187/186 (18.12). Kein Versand seit 18.12, keine Termin-/Telefonat-Zusagen, keine Kalendereinladungen — Boundary clean.
- Push-Stapel unverändert 2 Commits (`e186361` 49. Ratgeber, `32b2bb2` ops) — `git push origin main` bleibt HEADLINE-ASK; danach `python3 research/verify_wartung_live_251226.py`.
