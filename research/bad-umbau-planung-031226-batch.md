# Batch: bad-umbau-barrierefrei — Planungs-Schnell-Check + offizieller Normtext (03.12.2026)

**Auslöser:** GSC-Fenster 2026-11-23 bis 12-01 (research/gsc-daily.md), Handlungsempfehlung 5:
„wie plane ich ein barrierefreies badezimmer?" (3 Imp, Pos 5.3 — beste Position der Domain für
diese Query, volatil). Die Überlagerungs-Regel stand bereits im Artikel ([7][8], seit 01.12.);
offen war der 3-Fragen-Schnell-Check der SERP-Gewinner (verbraucherzentrale.de #2,
barrierefreie-immobilie.de #3) plus die Türrichtung, die im Artikel komplett fehlte.

## Änderungen an content-ready/bad-umbau-barrierefrei.json

1. **Body, Abschnitt 2 `paragraphs_after` (NEU, vor dem Internlink-Absatz):** Drei Normdetails
   für kleine Grundrisse — Drehflügeltüren dürfen nicht ins Bad hinein schlagen (Blockieren)
   + Notfall-Entriegelung von außen [11]; bodengleiche Dusche mit max. 2 % Gefälle zählt
   zugleich als WC-Bewegungsfläche [10]; Überlagerungsregel steht im Normtext, Abschn. 5.5.2,
   Fassung 2011-09 [12].
2. **Tabelle-Note aktualisiert:** Maße + Überlagerungsregel jetzt explizit auf den offiziell
   veröffentlichten Normtext (Fassung 2011-09, Planungsgrundlagen des BayStMF, Liste der
   Technischen Baubestimmungen) bezogen [12]; Ehrliche Grenze bleibt: DIN-Originalausgabe und
   Folgeausgaben nicht erworben, Fachbetriebsprüfung maßgeblich.
3. **FAQ „Wie plane ich ein barrierefreies Badezimmer?" zum 3-Fragen-Schnell-Check umgebaut**
   (Türrichtung → Flächen → Nutzung/Umsetzseite), ~145 Wörter (134-167-Fenster), Quellen
   [7][8][10][11][12].
4. **Abschnitt 2 ¶1:** Überlagerungs-Satz-Zitat um [12] (offizielle Quelle) ergänzt.
5. **Quellen [10][11][12] neu**, alle am 03.12.2026 live abgerufen und verbatim verifiziert.

## Quellen-Verifikation (03.12.2026, Forschung: research/verify_badumbau_planung_031226.py)

13/13 verbatim checks PASS — Evidence in research/evidence/bad-umbau-planung-031226/
(bfi_badplanung.html 418 KB, nullbarriere_bad.html 74 KB, stmb_planungsgrundlagen.pdf 865 KB
+ stmb_text.txt, verify_results.json, mobile-390-top.png):

- **[12] stmb.bayern.de PDF (OFFIZIELL, ltTB Bayern):** „5.5.2 Bewegungsflächen … Jeweils vor
  den Sanitärobjekten wie WC-Becken, Waschtisch, Badewanne und im Duschplatz ist eine
  Bewegungsfläche anzuordnen. Ausreichend ist eine Mindestfläche von 120 cm × 120 cm;
  150 cm × 150 cm R. Bewegungsflächen dürfen sich überlagern, siehe Bilder 14 und 15." —
  das PDF enthält den kompletten Normtext DIN 18040-2:2011-09. Damit ist die bisher nur aus
  Planungsportalen belegte Kerntabelle (120/150, Überlagerung) erstmals am offiziell
  veröffentlichten Normtext belegt.
- **[11] nullbarriere.de/din18040-2-bad.htm:** „Drehflügeltüren dürfen nicht in Bäder/
  Sanitärräume schlagen. Nur so kann das Blockieren der Tür verhindert werden. Türen müssen
  von außen entriegelt werden können."
- **[10] barrierefreie-immobilie.de (Update 10.11.2026):** „Die Badtür darf nicht ins Bad
  aufschlagen und muss sich von außen entriegeln lassen. Eine bodengleiche Dusche mit
  höchstens 2 % Gefälle kann zugleich als Bewegungsfläche fürs WC dienen und spart so Platz."
  + „Vor der Planung klären: Von welcher Seite setzt die Person um, und hilft eine zweite
  Person?" + 120×120/150×150/„Diese dürfen sich überlagern".

## Gates (alle grün)

- npm test (volle Kette): Python-Gates (test_site 45 S., test_articles 21, cross_links,
  titles_meta, llms-full 778.083 chars, measurement), Playwright **22/22 PASS**,
  test:partner ALL PASS.
- **Test-Fix in gleichem Commit:** tests/checklists.spec.mjs Spiegel-Map für badumbau-kosten
  war seit 1a4af1f veraltet (Builder 6/2/4→8/3/6 nachgezogen, Spec-Map nicht) — deterministischer
  TypeError an HEAD, unabhängig von diesem Content. Spec-Map auf [['ol',8],['table',3],['table',6]]
  korrigiert (die eigenen Kommentare der Spec verlangen die Same-Change-Aktualisierung);
  9/9 Checklisten-Tests grün.
- Content-Support-Gate (research/verify_badumbau_planung_content_031226.py): alle JSON-Keys
  im LAUNCH-HTML, 0 misses; neue Bausteine + 12 Quellen explizit geprüft.
  (Gate-Lektion: Renderer lässt nach Inline-Links ein Leerzeichen vor Satzzeichen — Gate
  normalisiert jetzt ` .` → `.`; Needle-Seite wandelt Markdown-Links in Linktext.)
- Mobil 390 px (research/mobile_check_badumbau_planung_031226.mjs): PASS, overflowX 0,
  FAQ-Antwort via textContent geprüft (collapsed `<details>` ist für innerText unsichtbar).
- Citability lokal **52.7** (Baseline live 52.5, Gate erfüllt), 9 optimale Blöcke, 15 Blöcke.

## Ausbau (Live nach Deploy)

1. `npm run build:launch` → commit → push → CI abwarten.
2. Live-Readback (robots, Kernsätze, 12 Quellen, SVG, Sitemap).
3. IndexNow-Resubmit bad-umbau-barrierefrei (+ Homepage).
4. Live-Scorer gegen 52.5-Baseline.

## Erfolgsmessung

„wie plane ich ein barrierefreies badezimmer?" (Pos 5.3-Baseline) und „hausnotruf-anbieter"
(Pos 26.5, Empf. 1) im nächsten GSC-Fenster (Miner läuft täglich) ablesen.

## Ausbau abgeschlossen (03.12., Commit 18ba446, CI-Run 47067476723 success)

- Push origin main: cfad496..18ba446.
- Live-Readback (research/verify_badumbau_planung_live_031226.py): **15/15 PASS** — robots
  index,follow; Türregel, 2-%-Dusche, 3-Fragen-FAQ, Normtext 5.5.2, Tabellen-Note, 12 Quellen,
  neue Quellen-URLs, canonical, H1, Sitemap 200 + Seite gelistet, Homepage 200, SVG 200,
  IndexNow-Key 200, IndexNow-Submit HTTP 200 (bad-umbau-barrierefrei + Homepage).
- **Live-Scorer 52.7** (evidence/scorer_live_after.json) = lokal 52.7; Gate „>= 52.5 live“
  erfüllt (Baseline cfad496), 15 Blöcke, 9 optimale Passagen.
