#!/usr/bin/env python3
"""Content-Gate Rollator-Versicherung 30.11.2026: LAUNCH-dist vs. JSON, Needles,
Quellen-Anker, Related-Reihenfolge, Early-CTA, JSON-LD, Absenzen (Partner/Marktpreise/Versicherer)."""
import json, pathlib, re, sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUG = "rollator-versicherung-haftpflicht"
DIST = ROOT / "dist" / f"{SLUG}.html"
ART = json.loads((ROOT / "content-ready" / f"{SLUG}.json").read_text(encoding="utf-8"))

fails, passed = [], 0


def check(name, ok, extra=""):
    global passed
    if ok:
        passed += 1
    else:
        fails.append(f"{name}: {extra}")


html = DIST.read_text(encoding="utf-8")


def clean(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("&amp;", "&").replace("&quot;", '"').replace("&#x27;", "'")
    return re.sub(r"\s+", " ", s)


page = clean(html)

# 1. robots + title + desc
check("robots index,follow", 'name="robots" content="index,follow"' in html or "index,follow" in html)
title = re.search(r"<title>(.*?)</title>", html).group(1)
check("title korrekt", title == "Rollator: Versicherung &amp; Haftpflicht — ZuhauseBleiben Kompass" or title == "Rollator: Versicherung & Haftpflicht — ZuhauseBleiben Kompass", title)
check("title laenge <=65", len(title) <= 65, str(len(title)))
desc = re.search(r'name="description" content="([^"]+)"', html).group(1)
check("desc == JSON", desc == ART["description"], desc[:60])
check("desc laenge <=160", len(desc) <= 160, str(len(desc)))

# 2. H1 + intro/lead
check("h1 == JSON", f"<h1>{ART['h1']}</h1>" in html)
leads = re.findall(r'<p class="lead">(.*?)</p>', html)
check("2 Lead-Absaetze", len(leads) == 2, str(len(leads)))
check("Lead1 direkte Antwort", "keine Versicherungspflicht" in leads[0])

# 3. Kernwortlaute live
needles = [
    "die durch Maschinenkraft bewegt werden",
    "6 Kilometer pro Stunde übersteigt",
    "mindestens jedoch 5 Euro und höchstens 10 Euro",
    "mindestens jedoch 7,50 Euro und höchstens 15 Euro",
    "treten am 1. Januar 2027 in Kraft",
    "Versicherungskennzeichen",
    "1. März eines Jahres bis zum Ablauf des Monats Februar",
    "Schuldeingeständnis",
    "Außenversicherung",
    "geliehene Sachen beziehungsweise Hilfsmittel im Tarif eingeschlossen",
    "Schäden am Kassen-Hilfsmittel sind nicht in jedem Fall abgedeckt",
    "mindestens 10 Millionen Euro",
    "unverzüglich Ihrer Versicherung melden",
    "gesetzliche Pflicht zur Haftung",
    "leihweise überlassen",
    "ärztliche Verordnung - ein Rezept",
]
for n in needles:
    check(f"needle [{n[:38]}...]", n in page)

# 4. Abschnitte alle gerendert (Heading + erstes Zitat je Abschnitt)
for i, s in enumerate(ART["sections"], 1):
    check(f"abschnitt-{i} heading", s["heading"] in page)
check("abschnitt count", len(ART["sections"]) == 9, str(len(ART["sections"])))

# 5. Tabelle
check("Tabelle gerendert", html.count("<table>") == 1 and html.count("<tbody>") == 1)
for row in ART["sections"][5]["table"]["rows"]:
    check(f"tabellenzeile [{row[0][:30]}...]", clean(row[0]) in page and clean(row[1]) in page)
check("tabellen-note", ART["sections"][5]["table"]["note"] in page)

# 6. Checkliste (bullets Abschnitt 8)
for b in ART["sections"][7]["bullets"]:
    plain = re.sub(r"\[\d+\]", "", b).strip()
    check(f"bullet [{plain[:32]}...]", plain in page)

# 7. FAQ (6) + Quellen-Anker 1..16 + URL-Liste
check("faq count", html.count("<details>") == len(ART["faqs"]) == 6, str(html.count("<details>")))
for i in range(1, 17):
    check(f"source-{i} anker", f'id="source-{i}"' in html)
for s in ART["sources"]:
    check(f"quelle url [{s['url'][:40]}]", s["url"] in html)
    check(f"quelle geprueft {s['checked_at']}", f"geprüft {s['checked_at']}" in html)
check("checked_at alle 2026-11-30", all(s["checked_at"] == "2026-11-30" for s in ART["sources"]))

# 8. Zitier-Integrität: alle [n] im Text <= 16 und jede Quelle mindestens einmal zitiert
body_html = html.split('<section class="sources">')[0]
cites = set(int(n) for n in re.findall(r"\[(\d+)\]", body_html))
check("zitate <= 16", max(cites) <= 16, str(sorted(cites)))
check("jede Quelle zitiert", set(range(1, 17)) <= cites, str(sorted(set(range(1, 17)) - cites)))

# 9. Related-Reihenfolge (Cross-Ziele vorne)
rel = re.findall(r'<section class="related">.*?<ul>(.*?)</ul>', html, re.S)[0]
rel_hrefs = re.findall(r'href="([^"]+)"', rel)
check("related genau 3", len(rel_hrefs) == 3, str(rel_hrefs))
check(
    "related Reihenfolge",
    [h.endswith("/rollator-auswahl-passform-kosten.html") for h in rel_hrefs] == [True, False, False]
    and rel_hrefs[1].endswith("/hilfsmittel-pflegekasse-uebernahme.html")
    and rel_hrefs[2].endswith("/pflegegrad-antrag-ablauf-fristen.html"),
    str(rel_hrefs),
)

# 10. Early-CTA (specialMap) + Checklisten-Anker-CTA
cta = re.search(r'href="([^"]+)" data-cta-id="compare_top"[^>]*>([^<]+)', html)
check("early-CTA Ziel rollator-auswahl", cta and cta.group(1).endswith("/rollator-auswahl-passform-kosten.html"), str(cta.groups() if cta else None))
check("early-CTA Label", cta and "Rollator richtig auswählen" in cta.group(2))
check("checklist_top auf abschnitt-8", 'href="#abschnitt-8"' in html)

# 11. Bild: KI-Kennzeichnung + Alt + caption
check("KI-Illustration Caption", "KI-Illustration" in html)
check("alt gesetzt", 'alt="Schematische Entscheidungshilfe' in html)
check("svg src", "/assets/images/rollator-versicherung-entscheidung.svg" in html)

# 12. JSON-LD: 3 Typen, FAQ-Fragen korrekt
ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
types = []
for blob in ld:
    types += [g.get("@type") for g in json.loads(blob).get("@graph", [])]
check("JSON-LD Typen", set(types) >= {"Article", "BreadcrumbList", "FAQPage"}, str(types))

# 13. Absenzen
absent = [
    ("awin", "awin"), ("rel-sponsored", 'rel="sponsored'), ("partner-placement", "data-partner-placement"),
    ("Allianz", "Allianz"), ("HUK", "HUK"), ("AXA", "AXA"), ("Devk", "Devk"), ("DEBV", "Generali"),
    ("foerderbetrag-4180", "4.180"), ("foerderbetrag-16720", "16.720"), ("KfW", "KfW"),
    ("preis-jahr", "Euro pro Jahr"), ("preis-monat", "Euro pro Monat"),
    ("kein-du", "du "), ("kein-empfehlung-wir", "empfehlen wir"),
]
for name, needle in absent:
    check(f"absenz {name}", needle not in page, f"{needle} gefunden")

# 14. Sie-Ansprache vorhanden
check("Sie-Ansprache", "Sie müssen" in page or "Sie können" in page or "Sie müssen den Schaden" in page)

print(f"Content-Gate: {passed} PASS, {len(fails)} FAIL")
for f in fails:
    print("FAIL", f)
sys.exit(1 if fails else 0)
