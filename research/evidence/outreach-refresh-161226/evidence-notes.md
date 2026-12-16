# Outreach-Refresh 16.12.2026 — Befunde je Ziel (Live-Abruf)

Abruf 16.12.2026, Scripte in diesem Ordner (fetch_outreach_targets_161226.py = Haupt-Script,_fetch_bag_press/fetch_press_channels/fetch_connectively = Nachfragen), Roh-JSON: outreach_targets_raw.json.

| Ziel | URL | Status | Befund |
|---|---|---|---|
| Oberberg-Nachrichten Impressum | oberberg-nachrichten.de/impressum | 200 | **redaktion@oberberg-nachrichten.de** (§ 5 DDG/§ 18 Abs. 2 MStV, ARKM Online Verlag, Enneststr. 3, Tel +49 179 6052100); anzeigen@ = Anzeigen mailbox (nicht genutzt) |
| Oberberg Homepage | oberberg-nachrichten.de/ | 200 | „mitwirken“/„bürgerzeitung“/„leserreporter“ **je 0 Treffer** → Oktober-Prämisse „Bürgerzeitung — Jeder kann mitwirken“ entfällt, D1 pitcht direkt die Redaktion |
| senioren-nachrichten Impressum | senioren-nachrichten.de/impressum/ | 200 | **kontakt@senioren-nachrichten.de**; redaktionell verantw. § 18 Abs. 2 MStV: Constantin von Tilly, Leipzig |
| pflege-infoportal Kontakt | pflege-infoportal.com/kontakt/ | 200 | **info@pflege-infoportal.com** |
| BAG RegA-Tabelle | wohnungsanpassung-bag.de/seite/259750/regionale-ansprechpartner.html | 200 | **mail@lk-wohnberatung.nrw** (Landeskoordinierung Wohnberatung NRW, Regentenstr. 42, 51063 Köln, Tel 0221 367 599 110) — (at)-Form auf der Seite |
| pressengers.de | pressengers.de/ | 200 | **KEINE Journalistenanfragen-Plattform** — Live-Seite = WordPress-Blog („pressengers – Wir sprechen WordPress“); Oktober-P0-1-Empfehlung tot |
| pressport.com | pressport.com/de/ + /de/signup/journalist | 200 | PM-Empfangs-/Absenderseite („kostenloses Journalisten-Abo“), kein Anfragen-Feed |
| openpr.de | openpr.de/journalisten/ + / | 403 | gesamtdomain 403 von unserem Egress (WAF-Verdacht, nicht als Link-Rot deklariert) |
| connectively.io | www.connectively.io/ | 200 | SPA (Body leer ohne JS); Domain aktiv. Presseberichte (web_search 16.12.): 100.000 Nutzer Juni 2026; Trust-Report Nov. 2026 (59.098 Expertenantworten/Monat) |
| Portal-Impressum (live) | zuhausebleiben-kompass.de/impressum.html | 200 | Affiliate-Transparenz-Wortlaut live; Betreiber Tobias Batke; USt-ID DE305157036 — Quelle für Vertrauensblock v2 |

Portal-Fakten-Quellen (Draft-Inhalt): content-ready/treppenlift-zuschuss.json (4.180 € je Maßnahme/16.720 € Grenze; Pflegegrade 1–5 laut BMG, kein Mindestpflegegrad), KfW-455-B-Stopp re-verifiziert 14.12.2026 (research/evidence/kfw-gist-refresh-141226/), PNOG-Stand aus Batch 15.12.2026 (Drucksache 21/9687, BMG-PM, gii — research/evidence/verhinderungspflege-gist-151226/).

Konsequenzen:
1. operations/outreach-drafts-growth.md komplett auf Fassung 16.12. gebracht (D1/D2/D4 neu gebaut, D3 Kontakt ergänzt, D5 Zahlen gegen Portalbestand geprüft, Antwort-Schablone für Journalistenanfragen neu).
2. research/GROWTH-BACKLOG.md: P0-1 korrigiert (pressengers tot), P0-2/P1-1/P1-2 mit verifizierten Adressen + Freigabe-Hinweis.
3. Versand aller Entwürfe = Betreiber-Freigabe (je Mail einzeln).
