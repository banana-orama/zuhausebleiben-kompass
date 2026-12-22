# PNOG-Verkündungs-Readback #4 + NotfVRG-Identifikation (22.12.2026, Cron 14:23)

## 1) PNOG-Verkündung: weiter ausstehend
- dco-care.de/wissen/pnog-radar (Abruf 22.12., `dcocare_221226.html`): „… vom Bundesrat am 18.12.2026 gebilligt – **Verkündung steht aus**" (identisch zum 21.12-Stand).
- gii SGB XI Index (`gii_sgb11_index.html`): Header „Zuletzt geändert durch Art. 3 G v. 14.12.2026 I Nr. 383" — PNOG (BR-Zustimmung 18.12.) noch nicht eingearbeitet; letzte eingearbeitete Änderung = BGBl. 2026 I Nr. 383 (14.12.2026).
- Web-Suche: keine BGBl-Veröffentlichung des Pflegeneuordnungsgesetzes auffindbar (22.12.).
- Direkter BGBl-Zugriff script-seitig nicht möglich: recht.bund.de = WAF-403 (`rb_suche.html`, `rb_rss_probe.xml`), www.bgbl.de Xaver = SPA-Shell ohne serverseitigen Listeninhalt (`bgbl_xaver_probe.html`). Readback-Stand daher auf drei konsistenten Signalen (Radar + gii-Header + Suche), BGBl-Direktabgleich bleibt Teil der 01.01.2027-Einheit.

## 2) Nebenfand: BGBl. 2026 I Nr. 383 = Gesetz zur Reform der Notfallversorgung (NotfVRG)
G v. 14.12.2026, verkündet 17.12.2026 (`notfvrg_383.pdf` = 403-Beleg; Volltext via buzer.de Artikelseiten + Suchresultat-Snippet der offiziellen PDF).
- **Artikel 3 ändert SGB XI** nur §§ 18c Abs. 2 S. 6 (MD-Hinweis auf vertrauliche Ombudsperson-Beschwerde, § 278 Abs. 3 SGB V), § 53d (MD-Bund-Koordination) und § 106c (buzer-Artikel-Header „SGB XI § 18c, § 53d, § 106c") → **keine Berührung mit unseren §§ 39/40/41/42a/45b-Claims**.
- **Artikel 1a ändert SGB V**: § 33 Abs. 8 Satz 3 „15 Euro" → „**10 Euro**" (Zuzahlungs-Cap bei zum Verbrauch bestimmten Hilfsmitteln je Monatsbedarf), **mWv. 30.07.2026 rückwirkend** (Art. 11 Abs. 2); ferner § 87 (Bewertungsmaßstab ePA) und § 223 (JAEG-Kalendertag). Geltung ab 18.12.2026, abweichend Art. 11 (buzer-Kopf).
- gii-live § 33 SGB V (`gii_sgb5_33.html`, 22.12.): Abs. 8 S. 3 trägt bereits „jedoch höchstens 10 Euro für den gesamten Monatsbedarf".
- **Content-Screen: null Defekt** — grep über data/*.json: keine „15 Euro"-Cap-Angabe, kein „Monatsbedarf"/„zum Verbrauch" — unsere Artikel haben die alte Cap nie ausgesagt; § 61-Zuzahlung (7,50/15 € ab 01.01.2027) bleibt separat und unverändert korrekt.

## 3) EStRG-Januar-Tagesordnung (gebuchter Trigger)
- Amtliche Tagesordnung der Sitzungen 120–122 (13.–15.01.2027), Stand 17.12.2026 (`to_120_122_jan2027.pdf`, 10 Seiten; Datei liegt in research/evidence/estrg2027-211226/): **„Einkommensteuerreformgesetz" = 0 Treffer**; einziger „Einkommensteuer"-Treffer = AfD-Erstlesung Direktvermarktungs-Zukaufsgrenzengesetz (ändert EStG, unrelated).
- 2. Januar-Sitzungswoche (25.–29.01.2027): noch keine TO publiziert → Monitoring-Buchung bleibt: PP/TO-Check in der 2. Januarwoche + gsc-daily-PP-Monitoring.
- Artikel-Edit umgesetzt: Status-Paragraph + Satz „Auch die amtliche Tagesordnung … [11]", Quelle [11] (bundestag.de-Blob „tagesordnung-komplett-kommende-woche-data.pdf", Stand 17.12.2026; **ACHTUNG: rotierender „kommende-woche"-Pointer** — lokale Kopie ist der Fixpunkt; bei der nächsten EStRG-Einheit URL-Semantik re-verifizieren).
- Stand-Daten: Status-Paragraph/Kompakt/FAQ 21.→22.12 (heute tatsächlich geprüft), Transparenz-Meta präzisiert („zuletzt am 22.12 geprüft – Gesetzeszitate aus dem am 21.12. abgerufenen Originaltext"), Bild-Caption bewusst 21.12 (gii-Abrufdatum real).
