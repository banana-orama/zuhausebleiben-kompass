# Batch: bad-umbau-barrierefrei — H2-/Anchor-Split „Antrag vor dem Umbaubeginn stellen" (24.12.2026)

## Trigger (gebuchter Slot)
gsc-daily 24.12 (research/gsc-daily.md): „barrierefreies bad umbau" (2/14.5, 3. identische
Band-Messung) — der gebuchte Content-Slot „H2-/Anchor-Check gegen das ADAC-/Förder-Muster"
war als nächster Eingriff verzeichnet. SERP-Frame (Proxy 24.12): 3 Wettbewerber tragen
explizit das „Antrag vor Beginn/Auftragsvergabe"-Framing; Funnel-Muster Planung → Zuschuss,
Antrag vor Auftragserteilung. Keine neuen Zahlen, kein doppelter Einbau (Absatz aus dc5d399).

## Eingriff (surgical line edit, kein json.dumps-Roundtrip)
- Absatz „Antrag vor dem Umbaubeginn stellen: …" (SGB XI § 40 Abs. 7 Entscheidungsfrist/
  Genehmigungsfiktion, Quelle [1], Stand dc5d399) aus der Sektion „Pflegekasse: Der
  Pflegegrad allein reicht nicht" in EIGENE Sektion verschoben (neue Position 10 von 13):
  H2 „Antrag vor dem Umbaubeginn stellen" — Wortform = etablierte Seiten-Prosa + SERP-Funnel.
- Lead-in de-dupliziert (Absatz beginnt jetzt direkt mit „Beantragen Sie den Zuschuss …");
  Zitate/Sups unverändert ([1] bleibt).

## Auswirkungsprüfung vor dem Build
- scripts/build-checklists.mjs: alle `sec:`-Indizes der drei Bad-Checklisten (0,2,3,6,7,8)
  liegen VOR der neuen Sektion (Index 9/0-basiert 8) → keine Index-Verschiebung betroffen;
  Playwright-Spiegelkarte unverändert nötig.
- llms-txt.py SUMMARIES/SECTION_MAP: slug-keyed, keine Abschnitts-Indizes.
- cross-links.json: slug-keyed. Early-CTA checklistIndex-Regex: keine Überschneidung.
- Kein FAQ-/H2-Duplikat; TOC gewinnt den Antrag-Anker.

## Gates
- npm test EXIT 0 (build, build:launch, test_site, test_articles=48, test_cross_links,
  test_titles_meta, test_llms_full 878.162 chars/48, build, test:measurement,
  test:consent, test:partner ALL PASS).
- Mobile-Gate 390px (research/verify_bad_umbau_anchor_mobile_241226.mjs, LAUNCH-dist,
  Domain→lokale dist geroutet): overflow 0 px, imgH 322, TOC-Eintrag true,
  #abschnitt-10 H2-Wortform + § 40 Abs. 4/Abs. 7 Text true, FAQ textContent true,
  5 Tabellen im Scroll-Container true, Sektion-9-Split true (4.180/16.720 bleiben,
  Genehmigungsfiktion entfernt). Screenshot: research/bad-umbau-antrag-anchor-241226-mobile-top.png
  (visuell geprüft: Layout intakt).
- GSC-Band-Messung (Imp-Tag-Rückkehr) bleibt offen — 22.12 war 0-Imp-Zeile, kein
  Erfolgsmessfenster vor 15.01-Gate-1 erwartbar.
