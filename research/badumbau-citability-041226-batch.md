# Batch 36 (2026-12-04, Cron 09:23) — badumbau-kosten Citability-Gate abgeschlossen

## Arbeitseinheit

**Verbesserung eines Kernartikels** (kein neues Briefing): badumbau-kosten auf das dokumentierte
+10-Citability-Gate bringen (Baseline 37.4, Gate 47.4). Vorlauf: Stand 03.12. = 44.1 (+6.7),
4 F-Blöcke + 3 D-Blöcke offen (research/geo-citability-baseline-301126.md).

## Stale-Finding-Korrekturen (vor Arbeit geprüft, NICHT implementiert)

1. **gsc-daily 04.12 „checklists.spec.mjs deterministisch rot an HEAD seit 1a4af1f" ist FALSCH.**
   Die Spiegel-Map steht bereits auf 8/3/6 (tests/checklists.spec.mjs:20), der Fix steckt im
   selben Commit 1a4af1f („nachgezogen (Build-Fix)"). Playwright-Spec-Lauf heute: 9/9 PASS.
   Der Miner-Eintrag beruht auf dem GSC-Fenster bis 02.12 bzw. auf Nicht-Ausführung der Suite.
2. **gsc-daily 04.12 Empf. 3 (H2-Wortform „Barrierefreies Bad umbauen …" auf
   /bad-umbau-barrierefrei.html) ist bereits live** — H1 + zwei H2-Wortformen + Antwortsektion
   exakter Wortlaut seit cc3a0dc/1a4af1f (03.12., Live-Readback + Scorer-Evidence). Live-Grep
   04.12. bestätigt beide Wortordnungen. Keine Aktion; Wirkung auf „barrierefreies bad umbau"
   (11 Imp, Pos 67.2) erst im nächsten GSC-Fenster bewertbar.
3. Rest-Empfehlungen 1/2/4/5 (kostenrechner, hausnotruf-anbieter, pflegegrad-2, wie-plane-ich):
   laut Mining „beobachten, keine Änderung" — befolgt.

## Content-Edits (content-ready/badumbau-kosten.json, 15 Patches)

Alle Zahlen bleiben Ledger-wertig (keine neue Zahl); alle Zitate verbatim erhalten; Datumsangaben
nur in wahrer „November 2026"-Form (alle 12 Quellen checked_at 17.11./30.11.2026):

- **sec9 „Grenzen dieses Ratgebers" → „Welche Grenzen hat dieser Ratgeber?"** (Frage-H2) +
  Neufassung: Direkt-Antwort + 3 nummerierte harte Grenzen (Bandbreiten keine Marktzahlen /
  Zuschüsse keine Zusage mit 4.180-Bezug / Regeln keine Beratung mit Förder-Ausnahme) +
  KfW-Stopp-(Stand)-Absatz mit Aufmaß-/Bestand-Grenze. 66w-F → 56/C.
- **sec4 „Drei Geldquellen"**: Aufzählung in 1)/2)/3)-Vollätze, Pflegekasse-Bullet in zwei
  Bullets geteilt (Ermessensleistung+Höchstbeträge / Fristen+Antrag), „Rechtsstand dieser
  Regeln: November 2026." + Belege-Satz. 132w (unter Fenster) → 151w, 49/D → 58/C.
- **sec2 „Drei Stufen"**: von ~10 Punkt-Tausender-Paaren auf 4 reduziert (Spannen 8.000–15.000
  und Komfort/Luxus stehen 1:1 in der Tabelle direkt darunter — Verweissätze statt Dubletten;
  Datum „am 17. November 2026" auspunktfrei); 2 echte Planungs-Sätze ergänzt. 49/D → 50/C.
- **sec5**: „(Stand 2026)"-Paren an KfW-Produktseiten-Zitat (Datum 30.11.2026 bleibt), „Nur
  Arbeitskosten zählen; Materialkosten bleiben außen vor." ([2]-konsistent), Rechtsstand-Satz.
  52/C → 58/C.
- **sec1/3/6/7/8**: je 1 wahrer Rechtsstand-/Prüfdatum-Satz + je 1 konkreter Nutzsatz
  (Posten-für-Posten-Vergleich, gleichem Leistungsumfang, Positionen prüfen/Lücken anfragen).
- **Scorer-Artefakt dokumentiert**: deutsche Punkt-Tausender („13.000") erzeugen im Scorer
  Split-Artefakte, die clarity_ratio und avg_sentence_length drücken — sec3 „Kostenbausteine"
  bleibt deshalb bewusst Zahlen-carryend bei 46/D (Inhalt schlägt Score; 1a4af1f-Begründung).

## Messung (research/score_local_file.py / score_detail_041226.py)

44.1 → **47.9 lokal** (Gate 47.4 = 37.4+10 erfüllt; +10.5). Noten 6C/5D/4F → **9C/3D/3F**
(D-Rest: Intro [out-of-scope laut Baseline-Notiz], sec3 Punkt-Zahlen-Artefakt, Quellenliste;
F-Rest: FAQ-/Passend-dazu-/CTA-Rahmen). 11 Blöcke im 134–167-Fenster (vorher 9).
Live-Messung nach Deploy: research/evidence/badumbau-citability-041226/ (scorer_live_after).

## Gates

- **NEU: research/verify_badumbau_citability_041226.py — 0 FAILS** (JSON-vs-HTML über alle
  Keys inkl. FAQ, 23 Zahlen/Passagen, 8 Verbatim-Zitate + KfW-Zitat 3x [sec2+sec5+FAQ],
  Quellen-Anker 1–12, Rechtsstand-Nova ≥6, Grenzen-1/2/3-Struktur, robots index,follow,
  Config-abgeleitetes Aroundhome-Placement [data-partner-placement + rel=sponsored],
  Formular-frei). Gate-Lektionen eingebaut: `[n]`-Strip auf Needle-Seite, `<script>`-Strip
  (JSON-LD), rel="sponsored noopener"-Prefix, Config-Check statt Pauschal-Absenz.
- Mobile 390 px **0 px Overflow** (research/check_mobile_badumbau_041226.mjs, Assets auf
  lokale dist geroutet; imgH 408 real, 4 Tabellen im Scroll-Muster, 1 CTA, 15 h2).
- **npm test EXIT 0** (llms-Dauer-Gate 182 PASS/44 Artikel/779.682 chars, Playwright consent
  22 passed, Partner A–F ALL PASS, test_articles 44, Sitemap 9 Checklisten-URLs).

## Deploy/Live-Readback/IndexNow

siehe launch-state 04.12. — Commit/CI/Run auf voller SHA, Live-Scorer-Messung gegen Gate 47.4,
Live-Gate-Skript gegen Produktion, IndexNow-Re-Submit der geänderten URL.

## Nächste Einheiten

1. GSC-Fenster abwarten: Wirkung der 03.12-Eingriffe (bad-umbau Wortformen, hausnotruf
   Kriterien) + dieser Runde auf „barrierefreies bad umbau" (67.2) und „treppenlift
   kostenrechner" (18.0) — Baseline-Disziplin: keine weiteren Änderungen an diesen Seiten
   vor der nächsten Messung.
2. Refresh-Trigger unverändert (§40/§35a-Kette, KfW-455-B-2027, MV-RL 01.01.2027,
   §61-SGB-V 01.01.2027).
3. Citability-Restseiten: alle 5 Baseline-Seiten ≥ Gate; optional JSON-LD-FAQ-Split als
   Renderer-Thema für ALLE Seiten (heute bewusst nicht angefasst — Querschnittsänderung).
