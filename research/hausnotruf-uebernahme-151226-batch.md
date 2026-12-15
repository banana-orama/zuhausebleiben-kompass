# Batch-Protokoll: Hausnotruf-Kostenübernahme-Briefing + Vergleichsseiten-Echo-Korrektur (15.12.2026)

**Lauf:** Cron 181b061be66d (SEO-Content und Bilder, Mo-Fr 12:20) · **Datum:** 2026-12-15
**Art:** Neues Briefing Nr. 47 (hausnotruf-uebernahme-pflegekasse) + Fakt-Korrektur auf 4 Stellen der Vergleichsseite (hausnotruf-kosten-anbieter-vergleich), selbes Commit.

## 1. Topic-Wahl (GSC-geführt, SERP-geprüft)

Die Hausnotruf-Finanzierungs-Intent-Familie taucht seit Wochen als Query-Gruppe auf, mappt aber auf die Vergleichsseite, die nur Kompaktabdeckung trägt:

- „kostenübernahme hausnotruf“ 3/27.0 — **7. Messung** im 27er-Grenzfall-Band (Ledger 15.12)
- „hausnotruf ab pflegegrad 1“ 2/74 — NEU 14.12
- „hausnotruf kosten pflegegrad 2“ 2/27.0 — Antrag-Zeile, seit 12.12 voll lesbar

**Cannibalisierungs-Gate:** grep über alle 46 JSONs: „Entlastungsbetrag“ 0× in Hausnotruf-Artikeln; kein Artikel zur Übernahme-/Finanzierungs-Strecke (Cluster-Präzedenz: treppenlift-finanzierung als Split von treppenlift-kosten). Vergleichsseite behält Vergleichs-Intent (Preise/Anbieter/Vertrag), neuer Artikel trägt Entscheidungs-Intent (wer zahlt wie viel, ab welchem Grad, Antrag).

**SERP (15.12., Such-API + gesund.bund/mkk/TK/AOK/R+V/GKV-SV-Abrufe):** Platz 1-8 = Kassen-Selbstdarstellungen (gesund.bund.de, mkk, VZ, TK, Heimat, AOK, R+V, GKV-SV) + Pflegetipp-Portale (pflegetipp, pflege-panorama, pflegekompass, aerzteverbund, pflege-expert24). Verbesserung: neutrale, Kassen-übergreifende Entscheidungshilfe mit Antragsweg, Eigenanteil-Mechanik und Rechtsabgrenzung — die Kassen-Seiten beantworten „was leistet MEINE Kasse“, aber niemand führt den Weg inkl. Fristen/Fiktion/Eigenanteil neutral zusammen.

## 2. Echo-Korrektur auf der Vergleichsseite (Fakt-Befund)

Die Vergleichsseite (28 Imp, stärkste Portal-Seite) schrieb **„bei Pflegegrad 2 oder höher übernimmt die Pflegekasse“** (Intro, PG1-Zeile „nicht pauschal zugesichert“, Tabellen-Note „von Pflegegrad 2 bis 5“, FAQ „Bei Pflegegrad 2 oder höher“) — ein Portal-Echo der VOR-2023-Regel. Heutige Live-Lage (alle am 15.12. abgerufen):

- VZ (Stand 29.07.2026): „Mit Pflegegrad übernimmt die Pflegekasse bis zu 27 Euro monatlich.“ (grad-agnostisch)
- TK (17.06.2026): „mindestens Pflegegrad 1“
- mkk: „Es liegt ein Pflegegrad vor“
- R+V: „Bereits ab Pflegegrad 1 übernimmt die Pflegeversicherung…“ + „bei allen Pflegegraden gleich aus“

**Korrektur (4 Stellen):** Intro → „ab Pflegegrad 1“, PG1-Zeile → „ab Pflegegrad 1: bis zu 27 Euro monatlich netto“, Note → „von Pflegegrad 1 bis 5“ + Prüfdatum 04.11→15.12 (echter Re-Check heute), FAQ → „Ab Pflegegrad 1…“ + Schluss-Satz ent-PG2-isiert. VZ-Quelle checked_at → 2026-12-15. Plus Pointer-Paragraph mit Inline-Link auf den neuen Ratgeber (GSC-Leser der Finanzierungs-Queries kommen auf dieser Seite an — der Link sitzt genau dort).

## 3. Fassungs-Check SGB XI (wichtige Rechtslage)

- **§ 40 SGB XI (konsolidiert, 15.12.):** Abs. 1 = Pflegehilfsmittel-Anspruch; **Abs. 3 Satz 4 = 10 %/max 25 € Zuzahlung** (konsistent zum Gist-Fix 14.12); Abs. 4 = Wohnumfeld (4.180/16.720); Abs. 6 = Pflegefachpersonen-Empfehlung (NEU im Bestand); Abs. 7 = 3/5 Wochen + Genehmigungsfiktion. **KEINE „ab Pflegegrad 1“-Erhaltungsklausel mehr im § 40** (Absenz im Ledger verankert) — die ab-PG1-Aussage wird bewusst NUR über Kassen-Quellen [3][4][6] belegt, nie als Paragraphen-Zeile ausgegeben.
- **§ 78 SGB XI:** Vertragsversorgung mit Pflegehilfsmitteln (GKV-SV-Seite zitiert ihn für Hausnotrufsysteme; „grundsätzlich mehrkostenfrei“, „genehmigungspflichtig“).
- **§ 45b SGB XI (Entlastungsbetrag 131 €):** Zweckbindung nennt Hausnotruf **NICHT** (Absenz-Check im Ledger) — Artikel grenzt bewusst ab, damit keine Entlastungsbetrag-Verwechslung entsteht (verhindert auch einen Fehler der Kassen-Echo-Seiten).

## 4. Artikel-Struktur

8 Sektionen (7 Frage-H2s + Fehler-Sektion), 5 FAQs als `<summary><h4>`, 1 Tabelle (Basistarif vs. Zusatzpaket), SVG-Schema-Grafik (Antragsweg 4 Schritte + Prüfband, KI-unterstützt gekennzeichnet), 10 Quellen alle checked_at 2026-12-15, Sie-Ansprache. Title 39+Suffix = 64/65. Blocklängen: 6/8 Sektionen im 134-167-Fenster (sec6 124 W, sec3 mit Note).

## 5. Gates

- **Ledger-Verbatim:** `research/verify_hausnotruf_uebernahme_151226.py` — **55/55 PASS** (34 Zitate über 10 Quellen + 2 Absenzen + 2 Arithmetik-Checks). Evidenz: `research/evidence/hausnotruf-uebernahme-151226/` (11 Rohseiten inkl. gii §40/§78/§45b).
- **Content-Coverage:** `research/verify_hausnotruf_uebernahme_content_151226.py` — **79/79 PASS** (alle JSON-Absätze/Tabellen/Note/FAQ im HTML, 10 Quellen-URLs, Figure+Dims 980×700, Related 3×, Early-CTA compare_top→Vergleichsseite, Kernzahlen, Korrektur-Stellen auf der Vergleichsseite, llms/llms-full/RSS/Sitemap).
- **Visual:** `research/verify_hausnotruf_uebernahme_visual_151226.mjs` — **284/284 PASS** (SVG getBBox vs. viewBox, pairwise text/text- + text/circle-Overlap nach Nummern-Kreis-Design-Ausnahme, Mobile 390 px: 0 px Overflow, TOC, 5 FAQ via textContent, Figure 248 px skaliert, 0 externe Non-Asset-Requests) + Vision-Inspektion sauber (keine Überlappungen/Abschneidungen).
- **Citability-Erstmessung:** 43.8 (17 Blöcke, 5 im Optimalfenster, 5C/10D/2F — D-Blöcke = FAQ/Chrome wie auf den kalibrierten Seiten).
- **Suite:** test_articles 47, test_site 75 Seiten/69 locs, titles ALL PASS, cross_links 47/29, npm test EXIT ___ (läuft beim Protokoll-Schreiben).

## 6. Konfiguration im selben Commit

- `data/cross-links.json`: Vergleichsseite [treppenlift-zuschuss, **uebernahme-pflegekasse**, kuendigen] (smartwatch weicht, bleibt über mobil-gps/Homepage/Pool versorgt); Kuendigungsseite [**uebernahme-pflegekasse**, vergleich, hilfsmittel]; rationale-Eintrag.
- `article-renderer.mjs`: specialMap-Eintrag (Early-CTA → Vergleichsseite) + INLINE_LINK_HREFS um /hausnotruf-uebernahme-pflegekasse.html, /pflegegrad-antrag-ablauf-fristen.html, /hausnotruf-fuer-paare.html erweitert (letzte beiden für Artikel-Prosa-Links).
- `research/llms-txt.py`: Summary + Topics-Liste um neuen Slug erweitert.
- `test_articles.py`: Zähler 46→47.

## 7. Nächste Einheiten

1. Nach Betreiber-Push: CI-Wait + Live-Readback (Artikel + Vergleichsseite) + IndexNow (Artikel, Vergleichsseite, Homepage).
2. GSC-Messband: qp-Zuordnung der drei Finanzierungs-Queries ab nächstem Fenster (Basis: alle auf Vergleichsseite) — Erwartung: Re-Mapping auf den neuen Artikel oder Imp-Plus auf der Vergleichsseite.
3. Paket-FAQ-Buchung auf der Vergleichsseite bleibt an 3+ Imps gebunden (1-Imp-Regel „hausnotruf paket“).
4. Verhinderungspflege-Gist-Refresh (Markteintritt-Job), MV-RL-Refresh 01.01.2027.
