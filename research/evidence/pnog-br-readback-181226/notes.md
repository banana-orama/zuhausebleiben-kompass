# PNOG-Bundesrat-Readback (18.12.2026, Cron 12:20)

## Frage
Hat der Bundesrat das PNOG auf der 1071. Sitzung (TOP 50, BR-Drs 727/26) beschlossen?

## Belegstand 12:2x CET
- Tagesordnung 1071. Sitzung (bundesrat.de/SharedDocs/TO/1071/tagesordnung-1071.html, Abruf 18.12. 12:2x, HTTP 200): TOP 50 „727/26 Gesetz zur Neuordnung der Pflegeversicherung (Pflegeneuordnungsgesetz)" — keine Entscheidung markiert.
- TOP-50-Detail (bundesrat.de/SharedDocs/TO/1071/tops/50.html?view=render[StandardBody], Abruf 18.12. 12:2x): Agenda-Zustand; **Gesetzeskategorie: Einspruchsgesetz**; angekündigte Reden 9 (Gerlach CSU/BY, Jung SPD/SL, Touré Grüne/SH, Philippi SPD/NI, Hofmann SPD/HE, Schenk SPD/TH, Hildenbrand Grüne/BW, Mieth Linke/MV, Linnemann CDU/BMG). Kein Ergebnis-Element.
- **NEU seit Vorcheck 17.12 — zwei Plenaranträge:**
  - **BR-Drs 727/2/26 (Thüringen, 17.12.26): Antrag auf Einberufung des Vermittlungsausschusses** („mit dem Ziel einer grundlegenden Überarbeitung des Gesetzes"). Einzelne Prüfbitten u. a.: langfristiger Erhalt des Entlastungsbetrags bei Pflegegrad 1 (Bestandsschutz bis 31.12.2026 wird beanstandet), weitere Punkte im TXT. => Wenn verabschiedet: Gesetz NICHT final (BT muss erneut entscheiden; 01.01.2027-Krafttreten ungewiss).
  - **BR-Drs 727/3/26 (Mecklenburg-Vorpommern, 18.12.26): Entschließung** (kein Verlangen-Vorbehalt): würdigt Nachbesserungen bei Entlastungsbetrag + Verhinderungspflege; fordert Streichung der Länder-Kofinanzierung des Digitalisierungs-Förderprogramms; erwartet Beibehaltung der Dynamisierung zum 01.01.2028. Entschließung = kein Gesetzesinhalt.
- Belege in diesem Verzeichnis: to-1071.html, top50.html, drs-727-2-26.bin/.txt (133 KB PDF), drs-727-3-26.bin/.txt (154 KB PDF). Abrufe 18.12.2026 12:2x–12:3x CET.

## Konsequenz
- Artikel-Status-Hebung („Bundesrat zugestimmt") ERST bei lesbarem Beschluss-Ergebnis (TOP-50-Detail oder Beschlüsse-Dokument 1071. Sitzung).
- Bounded Polling im selben Cron-Lauf; falls bis Laufende kein Ergebnis: Status ehrlich „noch nicht lesbar" buchen, Flip auf nächsten Lauf verschieben.

## Poll-Log (18.12., gleicher Lauf)
- 12:2x top50.html: kein Ergebnis. 12:3x p2/p3 + TO p3: kein Ergebnis. 12:5x p3 re-check: kein Ergebnis. 13:0x p4: kein Ergebnis. 13:2x p5: kein Ergebnis (TOP 50 noch nicht abgestimmt; Sitzung läuft).
- Probe Beschluesse-1071/sitzungen-1071-Muster: 404 (Ergebnisdokument noch nicht publiziert).

## READY-TO-FIRE Flip (naechster Lauf, Ausfuehrung erst bei lesbarem Beschluss-Ergebnis)
Pruefung: top50-p5.html (Abruf 13:2x). Outcome-Marker im TOP-Detail: Ergebnis/Beschluss/zugestimmt/Anrufung/Entschliessung.
1. Fall **Zustimmung ohne Vermittlungsanrufung** (727/2/26 durchgefallen):
   - verhinderungspflege-tagespflege-ueberblick.json sections[5].paragraphs[0] Satz 2 → „Der Bundesrat hat dem Gesetz am 18. Dezember 2026 zugestimmt; die wesentlichen Aenderungen treten zum 1. Januar 2027 in Kraft." — Caveat („koennen sich noch aendern") entfernen; [12] pflege.de → Bundesrat-Beschluss-Beleg (TOP-50-Detail oder Beschluss-Drs 727/26(B), URL erst bei Abruf feststellen), checked_at Abrufdatum.
   - treppenlift-foerderung-ohne-pflegegrad.json sections[1].paragraphs[1] → „Erstens ist das Gesetz beschlossen (Bundestag 11. Dezember 2026, Bundesrat-Zustimmung am 18. Dezember 2026), tritt aber erst zum 1. Januar 2027 in Kraft —"; [30] analog; Abrufstand-Absatz (paragraphs[2]) PNOG-Stand 18.12.2026 nur mit live-verifizierten Quotes heben.
   - operations/outreach-drafts-growth.md Zeile 92: Satzsatz auf „beschlossen, tritt zum 1.1.2027 in Kraft" (per Zeile-100-Anweisung).
2. Fall **Vermittlungsanrufung angenommen** (727/2/26 durchgesetzt): NICHT auf „zugestimmt" heben; Status „Bundesrat verlangt am 18.12.2026 die Einberufung des Vermittlungsausschusses; 01.01.2027-Krafttreten ungewiss", Beleg BR-Drs 727/2/26 + TOP-Detail; D4-Hook passt sich an (News-Hook staerker).
3. Gates danach: verify-Needles („vorgesehen"-Absenz), npm test lokal VOR Push, Live-Readback, IndexNow 2 URLs; Push bleibt Betreiber-Akt (cron_mode deny).
