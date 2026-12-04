#!/usr/bin/env python3
"""Content-/Quote-Gate badumbau-kosten (04.12.2026, Citability-Gate-Abschluss).

Prueft nach der +10-Citability-Runde (44.1 -> 47.9 lokal):
  A) JSON-vs-HTML-Coverage aller unterstuetzten Keys (paragraphs, bullets,
     paragraphs_after, table headers/rows/note, FAQ, Quellen-Anker 1-12)
  B) Alle Ledger-Zahlen im gebauten HTML (Tabelle UND Prosa-Schreibweisen)
  C) Alle Verbatim-Zitate aus Quellen [1][2][3][5][7][12] weiterhin exakt
  D) Neue Aussagen konsistent (Rechtsstand-Nova 2026, Stand-2026-Paren)
  E) LAUNCH: robots index,follow; KfW-Stopp-Zitat 2x; Zitier-Marker [1]-[12]
Laeuft gegen dist/badumbau-kosten.html (LAUNCH-Build, build:launch vorher!).
"""
import json
import re
import sys
from html import unescape

DIST = "dist/badumbau-kosten.html"
SRC = "content-ready/badumbau-kosten.json"

fails = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (" :: " + detail if detail and not cond else ""))
    if not cond:
        fails.append(name)


html = open(DIST, encoding="utf-8").read()
data = json.load(open(SRC, encoding="utf-8"))


def clean(text):
    t = re.sub(r"<script.*?</script>", " ", text, flags=re.S)  # JSON-LD/Script-Content ausnehmen
    t = re.sub(r"<sup[^>]*>.*?</sup>", " ", t, flags=re.S)  # Zitat-Anker entfernen
    t = re.sub(r"<[^>]+>", "", t)
    t = unescape(t)
    t = re.sub(r"\s+", " ", t)
    return t


def needle_clean(text):
    t = clean(text)
    t = re.sub(r"\[\d+\]", "", t)  # [n]-Marker auf der Needle-Seite strippen
    return re.sub(r"\s+", " ", t).strip()


flat = clean(html)
flat_norm = flat.replace("\u00ad", "").lower()

# --- A) JSON-vs-HTML-Coverage ---
strings = []


def collect(s):
    if isinstance(s, str):
        # Markdown-Links auf ihren Text reduzieren (Renderer emittiert <a>)
        s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
        strings.append(s)
    elif isinstance(s, list):
        for x in s:
            collect(x)
    elif isinstance(s, dict):
        for v in s.values():
            collect(v)


collect(data["intro"])
for sec in data["sections"]:
    collect(sec.get("paragraphs", []))
    collect(sec.get("bullets", []))
    collect(sec.get("paragraphs_after", []))
    t = sec.get("table")
    if t:
        collect(t.get("headers", []))
        collect(t.get("rows", []))
        if t.get("note"):
            strings.append(t["note"])
for f in data["faqs"]:
    strings.append(f.get("question", ""))
    a = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", f.get("answer", ""))
    strings.append(a)

missing = []
for s in strings:
    needle = needle_clean(s).replace("\u00ad", "")
    if len(needle.split()) < 3 or needle.startswith("http"):
        continue
    if needle.lower() not in flat_norm:
        missing.append(needle[:70])
check(f"A1 JSON-vs-HTML: alle {len(strings)} Strings", not missing, "fehlend: " + " | ".join(missing[:3]))

for i in range(1, 13):
    check(f"A2 Quellen-Anker source-{i}", f'id="source-{i}"' in html)

# --- B) Ledger-Zahlen ---
figures = [
    "4.180", "16.720", "1.200", "20 Prozent", "13.820",
    "8.000", "15.000", "25.000", "30.000", "40.000",
    "3.000 bis 7.000", "6.000 bis 12.000", "4.000 bis 10.000",
    "2.500 bis 5.500", "1.000 bis 2.500", "60 bis 180", "800 bis 2.500",
    "15 bis 20 Prozent", "455-B", "159", "§ 40", "§ 35a", "Absatz 3 Satz 2",
]
for f_ in figures:
    check(f"B1 Zahl/Passage live: {f_}", f_.lower() in flat_norm)

# --- C) Verbatim-Zitate (Quellen-Treue nach Umbau) ---
quotes = [
    "Einen Festpreis für den Badumbau gibt es nicht; Umfang, Boden, Leitungen und Ausstattung bestimmen die Kosten.",
    "können subsidiär",
    "Dies gilt nicht für öffentlich geförderte Maßnahmen, für die zinsverbilligte Darlehen oder steuerfreie Zuschüsse in Anspruch genommen werden.",
    "alle Vor-, Nach- und Nebenarbeiten berücksichtigen",
    "Erst den Antrag bei der Pflegekasse stellen, mit Kostenvoranschlag, dann die Zusage abwarten, und erst danach den Auftrag unterschreiben. Wer vorher beauftragt, riskiert eine Ablehnung.",
    "Manchmal reichen Haltegriffe und ein Duschhocker; manchmal ist die Dusche statt der Wanne der richtige Schritt, dann aber gleich mit allem, was dazugehört, in einem Antrag.",
    "Die meisten landen mit einem Teilumbau bei 8.000 bis 15.000 Euro.",
    "Bereits mit wenigen 1.000 Euro können Sie das Badezimmer an Ihre Bedürfnisse anpassen und somit Gefahrenquellen deutlich minimieren.",
]
kfw = flat.count("Diesen Zuschuss können Sie nicht mehr beantragen")
check("C1 KfW-Stopp-Zitat 3x (sec2+sec5+FAQ)", kfw == 3, f"count={kfw}")
for q in quotes:
    check("C2 Zitat verbatim: " + q[:44] + "…", clean(q).lower() in flat_norm)

# --- D) Neue Aussagen ---
check("D1 KfW-Stand-Paren (Stand 2026)", "(Stand 2026)" in flat)
check("D2 Rechtsstand-Nova Nov 2026 (>=6)", flat.count("November 2026") >= 6, f"count={flat.count('November 2026')}")
check("D3 Neue Grenzen-Headline", "Welche Grenzen hat dieser Ratgeber?" in flat)
check("D4 Grenzen 1/2/3-Struktur", all(x in flat for x in ["1) Bandbreiten sind keine Marktzahlen", "2) Zuschüsse sind keine Zusage", "3) Regeln sind keine Beratung"]))
check("D5 Stufen-Verweis auf Tabelle", "die volle Spanne nennt die Tabelle" in flat)
# Spannen nur noch in Tabelle (sec2-Prosa bewusst verdichtet): Tabelle muss beide tragen
check("D6 Komfort-Spanne via Tabelle", "Komfort 18.000 bis 25.000" in flat and "Luxus über 40.000" in flat)

# --- E) LAUNCH-Status + Config-abgeleitete Placement-Erwartung ---
check("E1 robots index,follow", 'name="robots" content="index,follow"' in html)
try:
    partners = json.load(open("data/partner-links.json", encoding="utf-8"))
    addressed = "badumbau-kosten" in json.dumps(partners)
except Exception:
    addressed = False
placement = 'data-partner-placement="aroundhome_badumbau_planung"' in html
sponsored = 'rel="sponsored' in html  # rel="sponsored noopener"
anzeige = ">Anzeige<" in html or "Anzeige</span>" in html or "Anzeige" in flat
if addressed:
    check("E2 Config-Placement umgesetzt (aroundhome)", placement and sponsored, f"placement={placement} sponsored={sponsored}")
else:
    check("E2 kein Partner-Marker (nicht config-adressiert)", not placement)
check("E3 Formular deaktiviert/abwesend", "<form" not in html.lower())

print()
print(f"ERGEBNIS: {len(fails)} FAILS")
sys.exit(1 if fails else 0)
