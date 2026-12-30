# Vorcheck 01.01.2027-Einheit (Teil 2) — § 61 SGB V / MV-RL / KfW-455-B — 2026-12-30

**Ergebnis in einem Satz: Alle drei 01.01-Befunde sind erneut live bestätigt (§ 61 trägt heute noch den Alt-Stand 5/10 €, MV-RL-Route offen ohne Nachfolger-Signal, KfW-455-B Fall a ohne Beträge) — der Flip morgen läuft gegen frische Readbacks; Content bleibt heute unangetastet (read-only).**

## 1. § 61 SGB V — Before-Bild für den 01.01-Flip (gii `sgb_5/__61.html`, latin-1, 30.12. live)

Verbatim aus dem gii-Text heute: „Zuzahlungen, die Versicherte zu leisten haben, betragen **10 vom Hundert des Abgabepreises, mindestens jedoch 5 Euro und höchstens 10 Euro**; allerdings jeweils nicht mehr als die Kosten des Mittels" (§ 61, Überschrift „Zuzahlungen").

- `mindestens jedoch 5 Euro` 1×, `höchstens 10 Euro` 1×; Neufassungs-Needles `7,50`/`15 Euro` **0×**.
- → gii konsolidiert den Änderungsstand (BGBl. 2026 I Nr. 228) **noch nicht**; morgen (01.01) erwartet: „mindestens jedoch 7,50 Euro und höchstens 15 Euro". Der Flip in der §61-Klasse (6 Dateien laut Plan Abschnitt 3) darf nur ausgeführt werden, wenn `__61.html` tatsächlich umgeschaltet hat — sonst bleibt die alte Zeitform stehen.
- Satz-Regex „Die Zuzahlung betr…" greift nicht (§ 61 formuliert anders) — Needle über „mindestens jedoch 5 Euro" geführt.

## 2. MV-RL / LFI-MV — Route bleibt offen (Fall b, Stand 30.12. live)

- Produktseite `lfi-mv.de/foerderfinder/personenaufzuege-und-lifte-barrierearmes-wohnen/` **200** (24.472 B, utf-8); RL-Lesefassung-PDF **200** (45.863 B — gestern 45,9 KB, byte-konsistent, kein Austausch des Dokuments).
- Seitentext: `31. Dezember 2026` 0×, `2027` 0× (das Geltungsende steht in der RL selbst, Nr. 9, am 29.12. verbatim dokumentiert); „Richtlinie" 2× im Kontext „Weitere Fördervoraussetzungen … entnehmen Sie bitte der Richtlinie" + Rechtsgrundlagen-Block („Lesefassung der Richtlinie inkl. Änderungserlasse (PDF 44,79 KB) … Vierte Verwaltungsvorschrift zur Änderung …").
- → kein Nachfolger-/Verlängerungs-Signal; Fall b (nur Datierungs-/Prüfstand-Bumps mit den Direktabrufen von heute, keine neuen Zahlen) unverändert.

## 3. KfW-455-B — Fall a unverändert, weiterhin ohne Beträge (Stand 30.12. live)

- Programmseite **200** (118.232 B, utf-8; `html.unescape` **vor** U+00AD-Strip — &shy;-Entity-Trap).
- Verbatim live: „Antragstellung ist auch in 2027 wieder möglich" + „In 2027 können Sie als privater Eigentümer, Mieter oder Vermieter wieder Zuschüsse für Maßnahmen zur Barrierereduzierung an Wohngebäuden bei der KfW beantragen." + „erst im Verlauf des Jahres 2027" 1×.
- **Beträge weiterhin nicht auf der Seite:** `4.000` 0×, `Wohneinheit` 0×, `Haushaltsmittel` 0× → der 01.01-Sweep (18 Dateien laut Plan Abschnitt 5) bleibt an „nur belegte Aussagen" gebunden; Stopp-/Wiederöffnungs-Sätze tauschen, Mengen offen lassen, Gist `e74e6705` mitziehen.

## Dateien (Rohabrufe, alle 30.12.2026)
`gii_sgb5_61.html` · `lfi_mv_produktseite_301226.html` · `lfi_rl_pdf_301226.pdf` · `kfw_455b_301226.html` · `vorcheck.py` · `extract.py`

Teil 1 des Vorchecks (MV-RL-Geltungsende + KfW-Signal, 29.12.): `../mvrl-kfw-vorcheck-291226/`. PNOG-Readback #9 heute: `../pnog-bgbl-readback-301226/`.
