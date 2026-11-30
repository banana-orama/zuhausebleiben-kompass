#!/usr/bin/env python3
"""Ledger für Briefing 17 bauen: Zitate werden SUBSTRING-VERIFIZIERT aus den
Evidenzdateien extrahiert (Verbatim-Garantie durch Extraktion, nicht Abtippen).
Schlägt fehl, wenn ein Zitat nicht wörtlich in der Evidenz steht."""
import json
import pathlib
import re

EV = pathlib.Path("research/evidence/hausnotruf-kuendigen-051126")

# (source-key, url, title, [quote-fragments — jeder muss verbatim in der Evidenz stehen])
DEFS = [
    ("vz_hausnotruf", "https://www.verbraucherzentrale.de/wissen/gesundheit-pflege/pflege-zu-hause/hausnotrufsysteme-erklaert-so-helfen-sie-im-notfall-funktionen-vorteile-kosten-10566",
     "Verbraucherzentrale: Hausnotrufsysteme erklärt – Funktionen, Vorteile, Kosten (Stand 29.07.2026)",
     ["Gut zu wissen: Der Hausnotrufanbieter muss Vertragspartner der Pflegekasse sein.",
      "Mit Pflegegrad übernimmt die Pflegekasse bis zu 27 Euro monatlich.",
      "Für die Kostenübernahme können Sie bei der Pflegekasse einen Antrag stellen. Das geht auch formlos.",
      "Die Kosten liegen meist je nach Leistung zwischen 27 und 40 Euro monatlich im Basistarif.",
      "Bereitstellung des Geräts"]),
    ("bgb_309", "https://www.gesetze-im-internet.de/bgb/__309.html",
     "§ 309 BGB – Klauselverbote ohne Wertungsmöglichkeit (Nr. 9, 13) (gesetze-im-internet.de)",
     ["eine den anderen Vertragsteil länger als zwei Jahre bindende Laufzeit des Vertrags",
      "das Vertragsverhältnis wird nur auf unbestimmte Zeit verlängert und dem anderen Vertragsteil wird das Recht eingeräumt, das verlängerte Vertragsverhältnis jederzeit mit einer Frist von höchstens einem Monat zu kündigen",
      "eine zu Lasten des anderen Vertragsteils längere Kündigungsfrist als einen Monat vor Ablauf der zunächst vorgesehenen Vertragsdauer",
      "an eine strengere Form als die Textform in anderen als den in Buchstabe a genannten Verträgen"]),
    ("bgb_312k", "https://www.gesetze-im-internet.de/bgb/__312k.html",
     "§ 312k BGB – Kündigung von Verbraucherverträgen im elektronischen Geschäftsverkehr (gesetze-im-internet.de)",
     ["gut lesbar mit nichts anderem als den Wörtern „Verträge hier kündigen“",
      "Der Unternehmer hat dem Verbraucher den Inhalt sowie Datum und Uhrzeit des Zugangs der Kündigungserklärung sowie den Zeitpunkt, zu dem das Vertragsverhältnis durch die Kündigung beendet werden soll, sofort auf elektronischem Wege in Textform zu bestätigen.",
      "Wenn der Verbraucher bei der Abgabe der Kündigungserklärung keinen Zeitpunkt angibt, zu dem die Kündigung das Vertragsverhältnis beenden soll, wirkt die Kündigung im Zweifel zum frühestmöglichen Zeitpunkt.",
      "kann ein Verbraucher einen Vertrag, für dessen Kündigung die Schaltflächen und die Bestätigungsseite zur Verfügung zu stellen sind, jederzeit und ohne Einhaltung einer Kündigungsfrist kündigen."]),
    ("bgb_355", "https://www.gesetze-im-internet.de/bgb/__355.html",
     "§ 355 BGB – Widerrufsrecht bei Verbraucherverträgen (gesetze-im-internet.de)",
     ["Der Widerruf muss keine Begründung enthalten. Zur Fristwahrung genügt die rechtzeitige Absendung des Widerrufs.",
      "Die Widerrufsfrist beträgt 14 Tage."]),
    ("bgb_356", "https://www.gesetze-im-internet.de/bgb/__356.html",
     "§ 356 BGB – Widerrufsrecht bei außerhalb von Geschäftsräumen geschlossenen Verträgen und Fernabsatzverträgen (gesetze-im-internet.de)",
     ["Das Widerrufsrecht erlischt spätestens zwölf Monate und 14 Tage nach dem in Absatz 2 oder § 355 Absatz 2 Satz 2 genannten Zeitpunkt.",
      "mit der vollständigen Erbringung der Dienstleistung, wenn der Verbraucher vor Beginn der Erbringung a) ausdrücklich zugestimmt hat, dass der Unternehmer mit der Erbringung der Dienstleistung vor Ablauf der Widerrufsfrist beginnt"]),
    ("bgb_1922", "https://www.gesetze-im-internet.de/bgb/__1922.html",
     "§ 1922 BGB – Gesamtrechtsnachfolge (gesetze-im-internet.de)",
     ["Mit dem Tode einer Person (Erbfall) geht deren Vermögen (Erbschaft) als Ganzes auf eine oder mehrere andere Personen (Erben) über."]),
    ("vz_widerruf", "https://www.verbraucherzentrale.de/wissen/vertraege-reklamation/kundenrechte/vertraege-wirksam-widerrufen-per-email-sms-oder-fax-das-muessen-sie-beachten-22947",
     "Verbraucherzentrale: Verträge wirksam widerrufen per E-Mail, SMS oder Fax (Stand 28.07.2026)",
     ["Grundsätzlich beträgt die Widerrufsfrist 14 Tage und beginnt bei Warenbestellung mit vollständigem Erhalt der Ware.",
      "Wurden Sie nicht oder nicht ordnungsgemäß über Ihr Widerrufsrecht informiert, beträgt die Widerrufsfrist 12 Monate und 14 Tage.",
      "Geben Sie alle notwendigen Daten zum Vertrag an und halten Sie die Widerrufsfrist ein.",
      "Heben Sie Beweise für den Widerruf gut auf und fordern Sie eine Bestätigung vom Vertragspartner."]),
    ("malteser", "https://www.malteser.de/hausnotruf.html",
     "Malteser: Hausnotruf – Anbieterangaben zu Tarifstruktur und Kündigung (gelisteter Partner)",
     ["Sie haben jederzeit die Möglichkeit, den Hausnotruf mit einer Frist von einem Monat zum Monatsende zu kündigen."]),
    ("malteser_faq", "https://www.malteser.de/hausnotruf/faq.html",
     "Malteser: Häufige Fragen zum Hausnotruf – Anbieterangaben zur Kündigung in Textform (gelisteter Partner)",
     ["Der Vertrag kann jederzeit in Textform, also per Brief, E-Mail, Fax oder über das Online-Formular, mit einer Frist von 1 Monat zum Monatsende gekündigt werden."]),
]

ledger = {"task": "hausnotruf-kuendigen", "checked_at": "2026-11-05", "sources": []}
misses = []
for key, url, title, quotes in DEFS:
    text = (EV / f"{key}.txt").read_text(encoding="utf-8")
    norm = lambda s: " ".join(s.split())
    # Extraktionsartefakte (Leerzeichen vor Satzzeichen aus <br>/<span>-Grenzen) glätten
    strip_punct = lambda s: re.sub(r"\s+([.,;:!?])", r"\1", norm(s))
    t = strip_punct(text)
    verbatim = []
    for q in quotes:
        if strip_punct(q) in t:
            verbatim.append(q)
        else:
            misses.append((key, q[:60]))
    ledger["sources"].append({"n": len(ledger["sources"]) + 1, "key": key, "url": url,
                              "title": title, "quotes": verbatim, "count": len(verbatim)})

out = pathlib.Path("research/hausnotruf-kuendigen-ledger.json")
out.write_text(json.dumps(ledger, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
total = sum(s["count"] for s in ledger["sources"])
print(f"ledger written: {out} · sources={len(ledger['sources'])} · quotes verbatim={total}")
if misses:
    print("MISSING (nicht verbatim gefunden):")
    for k, q in misses:
        print(f"  [{k}] {q}")
    raise SystemExit(1)
print("ALL QUOTES VERBATIM ✓")
