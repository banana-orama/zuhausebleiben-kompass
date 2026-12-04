# Kostenübernahme-Kalibrierung hausnotruf-vergleich (04.12.2026) — Evidenz-Notiz

## Anlass

gsc-daily 04.12., Empfehlung 4: Query „hausnotruf kostenübernahme“ (1 Imp, Pos 65.0 am 01.12.,
am 03.12. rausgefallen) soll laut Miner „denselben FAQ-Baustein auf die Schwester ausweiten“
bekommen. **Parent-Discovery vor dem Edit: eine Schwester mit diesem Slug existiert NICHT**
(content-ready hat 9 hausnotruf-*.json, davon keine kostenuebernahme-Datei) — die Query rankte
auf der Vergleichsseite selbst. Umsetzung daher als Kalibrierung auf der RANKING-Seite statt
als neuer Artikel (Kannibalisierungs-Gate: die Vergleichsseite trägt Sektion+FAQ+PG-Tabelle
bereits; ein neuer Artikel wäre Thin-Content-Duplikat derselben Antwortstruktur).

## Edit (2 Zeilen, content-ready/hausnotruf-kosten-anbieter-vergleich.json)

- Sektion [6] Heading: „Pflegekasse: 27 Euro monatlich, aber nur unter Voraussetzungen“ →
  **„Hausnotruf-Kostenübernahme durch die Pflegekasse: 27 Euro, aber nur unter Voraussetzungen“**
  (exakte Query-Wortform „Hausnotruf-Kostenübernahme“ in Heading-Initialposition).
- Erster Satz der Sektion als Direktantwort in Query-Form ersetzt (33 Wörter):
  „Eine vollständige Kostenübernahme für den Hausnotruf gibt es nicht: Die Pflegekasse
  beteiligt sich unter Voraussetzungen mit bis zu 27 Euro monatlich netto (April 2026) am
  Basistarif, nach Angaben der Verbraucherzentrale.[1]“
- **Keine neuen Zahlen, keine neuen Quellen**: 27-Euro/„(April 2026)“/MD-Prüfung sind die im
  Artikel bereits geführten [1]-Angaben (VZ, checked_at 2026-12-02).

## Quellen-Re-Verifizierung

`research/verify_vz_live_041226.py` — **5/5 PASS live am 04.12.** (VZ-URL aus dem Artikel-JSON,
nicht geraten; Erstlauf 404 wegen handgeschriebener Slug-Annahme → URL aus Quellenliste
übernommen, Lektion: Verify-Scripts ziehen die URL immer aus dem JSON).

## Gates

- Build-Gate `research/verify_kostenuebernahme_build_041226.py` **14/14 PASS** gegen LAUNCH-dist
  (neues H2 + neuer Satz live, alte Formulierungen 0×, TOC aktualisiert, JSON-LD 1 @graph-Block
  parse-valide mit Article/FAQPage/BreadcrumbList, 27-Euro-Muster ≥3×, PG-Tabelle/Note intakt,
  robots index,follow, Canonical).
- `npm test` **EXIT 0** (Artikel-JSON-vs-HTML-Coverage, cross_links, titles_meta, llms-full
  182 PASS/Korpus 779.775 chars, Playwright Consent 22, Partner A–F ALL PASS).
- Mobile 390 px (`research/check_mobile_hausnotruf_vergleich_041226.mjs`): **overflow 0 px**,
  Sektion-6-Assertions (H2 sichtbar, 5 PG-Zeilen, FAQ „Übernimmt die Pflegekasse“ per
  textContent — details-collapse-Lehre), 2 Partner-CTAs unverändert.
- Vision 2× (`mobile-s6-sektion.png`, `mobile-s6-tabelle.png`): H2 komplett lesbar, Direktantwort
  sauber, Tabelle 5/5 Zeilen mit Sups. **Zwei Test-Artefakte unterwegs dokumentiert:**
  1. Renderer-Nummerierung: Sektions-Index 6 (0-based) = `id="abschnitt-7"` — falscher
     id-Locator schoss zunächst die Nachbar-Sektion.
  2. CMP-Banner überdeckte die Element-Shots → Script klickt jetzt „Alle ablehnen“ vor den
     Screenshots (0 optionale Requests im verifizierten Zustand).

## Citability-Delta (ehrlich dokumentiert, Artefakt-Beleg)

- HEAD (c697f71-Stand): **51.2** (C8/D5/F1) → NEU: **50.1** (C7/D6/F1), Delta −1.1.
- Block-Debug `research/abq_comp_debug_041226.py`: der Verlust sitzt fast komplett im
  ABQ-Baustein „early answer“ (+15) der Sektion: der englisch-basierte Regex
  `\b(?:is|are|was|were|means?|refers?)\b` matchte bei HEAD das deutsche **„Was“** (Satzanfang,
  case-insensitive) — ein Regex-Zufallstreffer, kein Citability-Merkmal. Klarheit (+6) und
  Self-Containment (+22) sind unverändert. Bewusst NICHT gegen-gamet (Satz nicht auf „Was…“
  umgestellt, nur um den Scorer-Punkt zurückzugewinnen). Der 51,0-Gate-Wert galt als Receipt
  des 03.12-Commits; für diese Kalibrierung gilt: gleiche Beleglage + Query-Wortform, Score-
  Interpretation nur mit Artefakt-Wissen.

## Mailbox-Routine 04.12. (Pflicht je Lauf)

work-INBOX (240 neueste Einträge, 04.12. → 30.09.), Archiv, Kontakt, Sales-Mails + outreach-
All-Mail: **keine DSN („Undelivered Mail Returned to Sender“), keine Liftstar-/Artefact-/
Malteser-/Aroundhome-Antwort.** Sent 1036 (Resend an Jelezov) bleibt ohne DSN seit 30.11. →
zugestellt (hohe Konfidenz); Qualifizierungsrunde weiter offen auf Liftstar-Seite.

## Erfolgsmessung (nächste Fenster)

- „hausnotruf kostenübernahme“ (zuletzt Pos 65/rausgefallen): Rückkehr in die Top-60 wäre das
  Signal für die Wortform-Kalibrierung (IndexNow nach Deploy).
- „hausnotruf kosten pflegegrad 2“ (37.5, bester Wert): Messpunkt — Wirkung des 03.12-Blocks
  ist im Fenster 03.-11.12. ablesbar.
- „hausnotruf-anbieter“ (26.5 stabil): Miner-Regel bleibt — bei weiterhin ~26 erst Crawl-/
  Index-Diagnose der Vergleichsseite, nicht blind weiterbauen.
