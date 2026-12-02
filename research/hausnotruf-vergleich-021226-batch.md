# Batch-Protokoll: hausnotruf-kosten-anbieter-vergleich — 7-Verbände-Preistabelle (02.12.2026)

**Anlass:** GSC-Mining 02.12. (Fenster 22.–30.11.), Empfehlung 2+3: meistgesehene Seite
(/hausnotruf-kosten-anbieter-vergleich.html, 23 Imp) auf das SERP-Gewinner-Muster
„per-Anbieter-Tabelle mit Abrufdatum je Zeile" heben; Query-Familie
asb/caritas/drk/malteser hausnotruf kosten + hausnotruf anbieter (13 Varianten, 23 Imp).
Vorher-Zustand: 3-Zeilen-Tabelle (Malteser ohne Preis, VZ-Spanne, quellenloser
Platzhalter „Regionale Träger"); Caritas/Diakonie/AWO fehlten komplett (Live-Grep).

**Änderung:** Tabelle auf 8 Zeilen (Malteser, Johanniter, DRK, ASB, Caritas, Diakonie,
AWO, Marktspanne VZ) mit Quellenstand je Zeile erweitert; neue Quellen [5]–[12];
FAQ „Was kosten die Hausnotruf-Angebote der großen Verbände?" ergänzt; [1] und [3]
auf 02.12.2026 re-verifiziert (echter Re-Fetch, Claims bestätigt).

## Verbatim-Belege (alle heute 02.12.2026 live abgerufen, Evidence-Ordner
research/evidence/hausnotruf-vergleich-021226/)

- **[1] VZ** (vz_hausnotruf.html): „Der Basistarif liegt je nach Anbieter und Leistung
  meist zwischen 27 und 40 Euro monatlich." · „Mit Pflegegrad übernimmt die Pflegekasse
  bis zu 27 Euro monatlich." · „Seit dem 1. April 2026 liegen die bei 27 Euro monatlich." ·
  Zusatzleistungen „um weitere 30 bis 80 Euro erhöhen". (Grep „27 bis 40" schlug zunächst
  fehl — VZ wortet „zwischen 27 und 40"; kein Content-Drift.)
- **[5] Malteser /hausnotruf/kosten.html**: Paketpreis (monatlich): Grundsicherheit
  **27,00 €**, Komplettsicherheit **60,40 €**, Komplettsicherheit Plus **64,90 €** ·
  „bereits ab Pflegegrad 1 die Pflegekassen die Kosten für den Hausnotruf mit einem
  monatlichen Anteil von 27,00 € übernehmen können".
- **[6] Johanniter /hausnotruf/kosten/**: „Johanniter-Basispaket: Ab 27,00€ pro Monat
  (Kosten des Hausnotrufs ohne Pflegegrad)" · „Preise können je nach Verfügbarkeit
  regional abweichen." (Erster Pfad /dienstleistungen/… war Soft-404; korrekt:
  /dienste-leistungen/…)
- **[7] DRK-Bundesseite** (drk.de/…/hausnotruf/): Basispaket <strong> „> 27 Euro
  monatlich*“ — **wörtlich mit „>“ beschriftet** (gerendert im Browser verifiziert);
  Sternchen-Fußnote: „Bei Teilnehmenden mit anerkanntem Pflegegrad übernimmt die
  Pflegekasse in der Regel die Kosten des Basistarifs und die einmalige Anschlussgebühr."
  Interpretation offen gelassen: wir zitieren die Beschriftung unverändert.
- **[8] DRK KV Rhein-Hunsrück** (rhk.drk.de): „54,99 € * * Bei Kostenübernahme durch die
  Pflegekasse (27,00€): Eigenanteil 27,99 € zzgl. einmalige Verwaltungspauschale von
  49,99 € bei Anschluss." → zeigt echte regionale Abweichung vom Bundes-Wert.
- **[9] ASB** (asb.de/unsere-arbeit/pflege/pflege-zu-hause): keine Preise; „Dort erhalten
  Sie auch Informationen zu Verfügbarkeit, Leistungen und Kosten." (örtliche Gliederung) ·
  „Unsere Hausnotrufzentrale ist an jedem Tag im Jahr rund um die Uhr erreichbar."
- **[10] Caritas-Glossar** (caritas.de/glossare/hausnotruf): „Die entstehenden Kosten sind
  daher sehr unterschiedlich." Kein zentrales Tarifangebot.
- **[11] Diakonia Viersen Preisliste PDF** (Datei-Stand 03/2024 — im Artikel gekennzeichnet):
  „monatliche Grundpauschale von zurzeit 25,50 €" + „monatliche Pauschale 21,50 €"
  (Summe 47 €), Nachteinsatz 45 €.
- **[12] AWO Duisburg**: „Miete pro Monat: 27,00 €, mit Zuschuss der Pflegekasse: 0 €" ·
  „Miete pro Monat: 50,50 €, nach Zuschuss der Pflegekasse nur: 23,50 €" ·
  „Miete pro Monat: 60,50 €, nach Zuschuss der Pflegekasse nur: 33,50 €".

**Miner-Korrektur:** Empfehlung 3 des Miner-Runs 01.12. („DRK-Basispaket weiterhin
27,00 €") war ungenau: Die Bundesseite beschriftet „> 27 Euro monatlich*", und ein
Kreisverband rechnet 54,99 €. Die 27-€-Sicht stammt aus der Pflegekassen-Zuschusslogik
bzw. Regionalpreisen, nicht aus einem einheitlichen DRK-Bundespreis.

## Grenzen
- Keine Produkttests, keine Empfehlung; Hersteller-/Verbandsangaben mit Abrufdatum.
- Diakonia-Beispiel trägt Datei-Stand 03/2024 (ältester Beleg, bewusst gekennzeichnet).
- DRK-„>"-Beschriftung nicht interpretiert, sondern verbatim wiedergegeben.

## Gates (Ist-Ergebnis, 02.12.2026)
- npm test: VOLL Pass (build + build:launch + test_site + test_articles + cross-links +
  titles_meta + test_llms_full + measurement + 22 Consent-Playwrights + test:partner ALL PASS)
- Mobilcheck 390 px (research/mobile_check_hausnotruf_021226.mjs): overflowX 0, alle
  Preis-/Verbands-Needles im Build, 8-Zeilen-Tabelle, Sichtkontrolle Screenshot ok
- Commit a571231, CI 46842241042 success, Deploy live
- Live-Readback: 17/17 Needle-Patterns in https://zuhausebleiben-kompass.de/
  hausnotruf-kosten-anbieter-vergleich.html, robots index,follow, Sitemap-Eintrag ok,
  home/llms 200; IndexNow 200 (2 URLs)
- Miner-Note: gsc-daily.md Nachtrag um „Empf. 2+3 erledigt" ergänzt
