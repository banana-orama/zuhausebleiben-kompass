#!/usr/bin/env python3
"""Build-Gate 04.12.: Kostenuebernahme-Kalibrierung auf der hausnotruf-vergleich Seite.
Prueft gegen LAUNCH-dist (build:launch war direkt davor gelaufen)."""
import re, sys, json
from html import unescape

DIST = "dist/hausnotruf-kosten-anbieter-vergleich.html"
raw = open(DIST, encoding="utf-8").read()
page = unescape(raw)
# renderer leaves a space before punctuation after tag strip; normalize
clean = re.sub(r"\s+", " ", page)

NEW_HEAD = "Hausnotruf-Kostenübernahme durch die Pflegekasse: 27 Euro, aber nur unter Voraussetzungen"
NEW_SENT = ("Eine vollständige Kostenübernahme für den Hausnotruf gibt es nicht: Die Pflegekasse "
            "beteiligt sich unter Voraussetzungen mit bis zu 27 Euro monatlich netto (April 2026) "
            "am Basistarif, nach Angaben der Verbraucherzentrale.")
OLD_HEAD = "Pflegekasse: 27 Euro monatlich, aber nur unter Voraussetzungen"
OLD_SENT = "Was die Pflegekasse zum Hausnotruf beiträgt, ist im Basistarif gedeckelt"

fails = []
def check(name, cond):
    print(("PASS" if cond else "FAIL"), name)
    if not cond:
        fails.append(name)

# normalize punctuation-space for needles containing ", aber" etc.
norm = lambda s: re.sub(r"\s+", " ", s)
nrm = norm(clean)

check("neues H2 live", norm(NEW_HEAD) in nrm)
check("neuer Lead-Satz live", norm(NEW_SENT) in nrm)
check("altes H2 0x", norm(OLD_HEAD) not in nrm)
check("alter Lead-Satz 0x", norm(OLD_SENT) not in nrm)
check("Kostenübernahme >= 2x auf der Seite", clean.count("Kostenübernahme") >= 2)
check("Sup [1] im Sektionsfenster", bool(re.search(
    r"Hausnotruf-Kostenübernahme.*?Verbraucherzentrale\.\s*(<sup|<a)", clean, re.S)))

# TOC carries the new heading
check("TOC-Eintrag neu", norm(NEW_HEAD) in norm(re.search(r'<nav class="article-toc".*?</nav>', clean, re.S).group(0)))

# JSON-LD: renderer konsolidiert alle Typen in EINEN @graph-Block
ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
ok = True
types = []
for blob in ld:
    try:
        g = json.loads(blob)
        types = [n.get("@type") for n in g.get("@graph", [])]
    except Exception as e:
        ok = False; print("  ld+json parse error:", e)
check("JSON-LD parse-valide (%d Block)" % len(ld), ok and len(ld) == 1)
check("JSON-LD @graph 3 Typen (Article/FAQPage/BreadcrumbList)",
      {"Article", "FAQPage", "BreadcrumbList"}.issubset(set(types)))

# 27-Euro-Kernzahlen unveraehndert (Sektion + Tabelle + FAQ)
check("27 Euro-Muster unverändert (>=3x)", len(re.findall(r"27[,.0]* ?(Euro|€)", clean)) >= 3)
check("PG-Tabelle intact (Pflegegrad 5 Zeile)", "Pflegegrad 5" in clean)
check("PG-Note intact", "pflegegrad-unabhängig" in clean)

# robots/canonical im LAUNCH-Modus
check("robots index,follow", re.search(r'name="robots" content="index,follow"', raw) is not None)
check("canonical auf eigene URL", re.search(r'rel="canonical" href="https://zuhausebleiben-kompass\.de/hausnotruf-kosten-anbieter-vergleich\.html"', raw) is not None)

# Partner-Marker unverändert (kein Awin-Intro auf dieser Seite - Malteser-only Art: haenge nicht an)
print()
if fails:
    print(f"ERGEBNIS: {len(fails)} FAILS: {fails}")
    sys.exit(1)
print("ERGEBNIS: ALL PASS")
