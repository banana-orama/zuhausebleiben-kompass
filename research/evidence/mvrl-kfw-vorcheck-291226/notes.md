# Vorcheck 01.01-Einheit: MV-RL (RLPaBaWo M-V) + KfW-455-B — 2026-12-29

**Ergebnis in einem Satz: MV-RL = Fall b (kein Nachfolger dokumentiert, Geltungsende 31.12.2026 aus der Primärquelle verbatim bestätigt) und KfW-455-B = Fall a ohne Beträge — beide 01.01-Befunde sind damit vorab belegt; Content-Flips bleiben gemäß `operations/ready-to-fire-010127.md` im 01.01-Fenster (dieser Vorcheck ist komplett read-only).**

## 1. MV-RL (Region Mecklenburg-Vorpommern, `data/region-mecklenburg-vorpommern.json`)

### 1.1 Wichtigster Befund: LFI-Server heute DIREKT abrufbar
Die Region-Seite basiert (Stand 27.11.2026) auf Internet-Archive-Snapshots vom 08./09.11.2026, „weil die Förderbank-Seite automatisierte Abrufe blockiert". **Heute 29.12. liefert lfi-mv.de mit normalem Browser-UA HTTP 200:**
- Produktseite `…/foerderfinder/personenaufzuege-und-lifte-barrierearmes-wohnen/` — 200, 24.472 B (Roh-HTML in diesem Verzeichnis)
- RL-Lesefassung-PDF `lesefassung-richtlinie-inkl-aenderungserlasse.pdf` — **200, 45.863 B** (Roh-PDF + Layout-Text)
- Merkblatt-PDF — 200, 35.527 B (Layout-Text)

→ Die 01.01-Einheit kann alle LFI-Quellen **direkt** re-verifizieren; beim Fall-b-Bump werden standLine/Quellen-Labels von der Archive-Snapshot-Form auf Direktabriuf umgeschrieben (Aussage „Abruf blockiert" ist seit heute überholt).

### 1.2 Geltungsklausel aus der Primärquelle (RL-Lesefassung, Direktabruf 29.12.)
Nr. 9 „Inkrafttreten, Außerkrafttreten" verbatim (Layout-Text `lfi_rl_pdf_layout.txt`):

> „Diese Verwaltungsvorschrift tritt mit Wirkung vom 01. Januar 2026 in Kraft und am 31. Dezember 2026 außer Kraft."

- „2027" im gesamten RL-Text: **0×** → kein Verlängerungs-/Nachfolger-Stand in der Lesefassung.
- „Treppenlift" 2× (Nr. 2.1 Personenaufzüge und Lifte: „Nachrüstung von barrierefreien Personenaufzügen, Treppenliften oder anderen mechanischen vertikalen Personenfördersystemen … an oder in Wohngebäuden mit Miet- und Genossenschaftswohnungen") — Treppenlift-Förderfähigkeit bleibt im Wortlaut belegt.
- Beträge im RL als Leerzahl-Form: „15 000" 2×, „30 Prozent" 5× („4.500" nicht im RL-Text — die max.-4.500-€-Angabe trägt die Region-Seite aus der Ministeriums-PM 12.08.2026 verbatim „bis zu 4.500 Euro Förderung für Treppenlifte" + Merkblatt-„15.000"; Arithmetik 30 % × 15.000 konsistent).

### 1.3 Kein Nachfolger-Signal (5 Pfade, alle 29.12.)
1. LFI-Produktseite LIVE: „2027" 0×, „Geltungsjahr" 0×, „außer Kraft" 0×, „nicht mehr" 0×; „30 % von max. 15.000 EUR" + 12-Monats-Fertigstellung verbatim bestätigt.
2. Wayback-Snapshot 08.12.2026 vs. LIVE: Needle-Tabelle identisch (die „2027"-Zählung im Snapshot = Wayback-Toolbar-Kalender „Nov DEC Jan 08 2025 2026 2027", Toolbar-Chrome-Artefakt).
3. Wayback-CDX (01.11.–30.12.2026): neueste Produktseiten-Snapshots 08.12./13.12., RL-PDF-Snapshots 08.12.–14.12. (revisit = unverändert, gleicher Digest seit 08.11.).
4. Landesportal mecklenburg-vorpommern.de/seite/wohnraumfoerderung: „RLPaBaWo" 0×, „2027" 0×, „außer Kraft" 0×; kein Nachfolger-Dokument in der Downloads-Liste (nur Vierte-VwV-PDF Aug 2026 + Lesefassung-DOCX). „Modernisierungsrichtlinie" 10× = anderes Programm (Wohnraumförderung-Darlehen, Förderkonditionen 01.03.2024) — kein RLPaBaWo-Nachfolger.
5. Websuche „Personenaufzüge und Lifte barrierearmes Wohnen 2027": keine Nachfolge-/Verlängerungs-RL 2027 in Top-6.
- Dead end dokumentiert: `regierung-mv.de/serviceassistent/download?id=1602564` liefert eine HTML-Shell (338.978 B, `<!DOCTYPE html>…`), nicht das Dokument — Downloads laufen über die Landesportal-Datei-URIs, für den 01.01-Bump aber ohnehin nicht nötig (LFI-Direktabruf reicht).

### 1.4 Konsequenz für die 01.01-Einheit (Fall b wie geplant)
- KEINE Zahlen erfinden; nur: Prüfstand-/Abruf-Daten bumpen (echter Direktabruf 01.01. mit fresh checked_at), kurze „2027-Lage"-Zeile, standLine/Quellen-Labels auf Direktabruf umschreiben.
- Betroffene Sätze laut Plan: Geltungsjahr-FAQ („…am 31. Dezember 2026 außer Kraft" + Prüfstand 27.11.2026), „Was gilt nach dem 31.12.2026?"-FAQ, Tabelle-Zeile „Geltungsjahr 2026 beachten", Checklisten-Bullet „Geltungsjahr im Blick behalten".

## 2. KfW-455-B (29.12. Re-Readback, `kfw_455b_291226.html`)

UTF-8 → `html.unescape` → U+00AD-Strip (Reihenfolge beibehalten). **Fall a unverändert, verbatim live:**
- „Antragstellung ist auch in 2027 wieder möglich" 1×
- „In 2027 können Sie als privater Eigentümer, Mieter oder Vermieter wieder Zuschüsse für Maßnahmen zur Barrierereduzierung an Wohngebäuden bei der KfW beantragen."
- „Im Rahmen der Aufstellung des Bundeshaushalts 2027 wurden wieder Bundesmittel für das Programm bereitgestellt."
- „Es wird derzeit geprüft, inwiefern die Förderbestimmungen für einen Förderstart im Jahr 2027 angepasst werden."
- „Die Förderung startet daher erst im Verlauf des Jahres 2027."
- **Beträge weiterhin nicht auf der Seite: „4.000" 0×, „Wohneinheit" 0×** → die 01.01-Sweep-Regel bleibt: nur belegte Aussagen tauschen, Mengen offen lassen (kein „bis zu 4.000 €/WE" ohne Live-Beleg).
- Der Ratgeber-Teil des Sweeps ist durch Commit `7bcf2ff` (28.12., pushed) erledigt; verbleiben die Region/content.json-Flip-Karten in `research/foerderstatus.md`.

## Skripte in diesem Verzeichnis
`precheck.py` (KfW + LFI + CDX + Landesportal) · `deepcheck.py` (LFI-Snapshot-Diff + Landesportal-Kontexte) · `typecheck.py` (Dateityp-Check + Toolbar-Artefakt) · `docs.py` (LFI-Direktabruf-PDFs) · `rldetails.py` (RL-Zitate) — alle read-only.
