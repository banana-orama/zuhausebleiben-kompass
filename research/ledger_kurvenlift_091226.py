#!/usr/bin/env python3
# Append Kurvenlift-Quellen (Abruf 09.12.2026) mit Verbatim-Quotes zum Projekt-Ledger citations-ledger.json.
# Alle Quotes stammen wortwoertlich aus den in research/evidence/kurvenlift-091226/ gespeicherten Seitenabrufen.
import json, re, html, os

EV = "research/evidence/kurvenlift-091226"

def clean(p):
    t = open(os.path.join(EV, p), encoding='utf-8', errors='replace').read()
    t = re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>|<!--[\s\S]*?-->|//-->','',t)
    t = html.unescape(t); t = t.replace('\u00ad','')
    t = re.sub(r'<[^>]+>',' ',t)
    return re.sub(r'\s+',' ',t)

srcs = {
    "tke-home-091226.html": clean("tke-home-091226.html"),
    "lifta-kurvig.html": clean("lifta-kurvig.html"),
    "hiro-treppenlift.html": clean("hiro-treppenlift.html"),
    "hiro-mieten-091226.html": clean("hiro-mieten-091226.html"),
    "hiro-gebrauchte-091226.html": clean("hiro-gebrauchte-091226.html"),
    "vz-treppenlifte-091226.html": clean("vz-treppenlifte-091226.html"),
    "gii-sgb11-40-091226.html": clean("gii-sgb11-40-091226.html"),
}

def normq(s):
    s = re.sub(r'\s+([.,;:!?])', r'\1', s)
    return re.sub(r'\s+', ' ', s)

srcs = {k: normq(v) for k, v in srcs.items()}

entries = [
    (6, "https://www.tke-homesolutions.de/", "TK Home Solutions: Treppenlift-Modelle und Preisliste (S100/S200, Ab-Preise, Kostenuebersicht)", "2026-12-09", "tke-home-091226.html", [
        "Treppenlift / Sitzlift kurvige Treppe im Innenbereich ab € 10.000,-",
        "Treppenlift / Sitzlift gerade Treppe im Innenbereich ab € 5.300,-",
        "Kurvige Treppenlifte werden nur selten zur Miete angeboten, weil sie meist Maßanfertigungen sind – hier ist ein Kauf häufig die sinnvollere Lösung.",
    ]),
    (7, "https://www.lifta.de/treppenlift/kurvige-treppe", "Lifta: Treppenlift fuer kurvige Treppen — Einbau, Modelle und Kosten", "2026-12-09", "lifta-kurvig.html", [
        "Das leitende Schienensystem wird exakt auf die jeweilige Treppenform abgestimmt und individuell angefertigt – inklusive aller Biegungen.",
        "Nicht jedes Modell eignet sich für sehr enge Wendeltreppen",
        "Individuelle Fertigung verlängert ggf. die Lieferzeit",
        "Auf Basis des Aufmaßes wird die Schiene individuell geplant und passgenau gefertigt.",
        "In der Regel dauert der Einbau nur wenige Stunden und kommt ohne aufwendige Umbauarbeiten aus.",
    ]),
    (8, "https://hiro.de/treppenlift/", "HIRO LIFT: Treppenlifte — Massanfertigung fuer gerade, kurvige und Wendeltreppen", "2026-12-09", "hiro-treppenlift.html", [
        "Ein HIRO Treppenlift ist eine Maßanfertigung für gerade, kurvige und Wendeltreppen im Innen- und Außenbereich.",
        "Die Pflegekasse bezuschusst den Einbau eines Treppenlifts ab Pflegegrad 1 mit bis zu 4.180 Euro je Maßnahme.",
    ]),
    (9, "https://hiro.de/treppenlift-mieten/", "HIRO LIFT: Treppenlift mieten — Fahrbahn-Einzelanfertigung bei kurvigem Verlauf", "2026-12-09", "hiro-mieten-091226.html", [
        "Bei einem kurvigen Fahrbahnverlauf (wie auf den drei unteren Bildern) ist in der Regel jede Fahrbahn eine Einzelanfertigung.",
    ]),
    (10, "https://hiro.de/gebrauchte-treppenlifte-jahreslifte/", "HIRO LIFT: Gebrauchte Treppenlifte (Jahreslifte) — kurvige Fahrbahn nicht uebertragbar", "2026-12-09", "hiro-gebrauchte-091226.html", [
        "Insbesondere bei einem kurvigen Treppenlift wird man eine bestehende Fahrbahn nicht einfach in ein anderes Treppenhaus einbauen können, denn kein Treppenhaus gleicht dem anderen.",
    ]),
    (11, "https://www.verbraucherzentrale.de/wissen/gesundheit-pflege/pflege-zu-hause/treppenlifte-das-muessen-sie-ueber-planung-und-umsetzung-wissen-10711", "Verbraucherzentrale: Treppenlifte — das muessen Sie ueber Planung und Umsetzung wissen", "2026-12-09", "vz-treppenlifte-091226.html", [
        "Lifter lassen sich in fast jedem Treppenhaus installieren. Auch für enge Wendeltreppen gibt es Lösungen. Der Einbau ist jedoch kompliziert und erfordert sorgfältige Planung.",
        "Vereinbaren Sie möglichst einen Festpreis für den Einbau. Bei einem Kostenvoranschlag ist eine Überschreitung bis zu 20 Prozent ohne Anzeige möglich.",
        "Bei Versprechen wie \"Maßanfertigung und Lieferung sofort\" sollten Sie skeptisch werden.",
    ]),
    (12, "https://www.gesetze-im-internet.de/sgb_11/__40.html", "§ 40 SGB XI — Pflegehilfsmittel und wohnumfeldverbessernde Massnahmen (gesetze-im-internet.de)", "2026-12-09", "gii-sgb11-40-091226.html", [
        "Die Zuschüsse dürfen einen Betrag in Höhe von 4 180 Euro je Maßnahme nicht übersteigen.",
    ]),
]

d = json.load(open('citations-ledger.json'))
have = {s['id'] for s in d['sources']}
added = []
for sid, url, title, acc, evf, quotes in entries:
    if sid in have:
        continue
    qok = []
    for q in quotes:
        qq = q.replace('"', '\u201c')  # gii/utf8 variants
        ok = q in srcs[evf] or qq in srcs[evf] or q.replace('\u201c','"') in srcs[evf]
        if not ok:
            print(f"WARN quote nicht verbatim in {evf}: {q[:70]}...")
        qok.append({"text": q, "verified": ok})
    d['sources'].append({"id": sid, "url": url, "title": title, "accessed": acc,
                         "evidence_file": os.path.join(EV, evf), "quotes": qok})
    added.append(sid)

json.dump(d, open('citations-ledger.json','w'), ensure_ascii=False, indent=2)
open('citations-ledger.json','a').write('\n')
print("added ids:", added, "| total:", len(d['sources']))
