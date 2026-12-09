#!/usr/bin/env python3
# Live-Readback Kurvenlift Citability-Rewrite (09.12.2026, Cron 14:23): öffentliche URL,
# Deploy-Poll (GitHub Pages lag), Frage-H2s live, alte H2-Spuren 0×, summary-h4 6×,
# TOC-Zwei-Listen-Struktur, Early-CTA #abschnitt-15, Kernzahlen, robots/canonical,
# Korpus live.dist.
import re, sys, time, urllib.request

URL = "https://zuhausebleiben-kompass.de/treppenlift-kurvige-treppe.html"
NEEDLES = [
    # neue Frage-H2s (H2-Body)
    "<h2>Was heißt die Kurve für den Treppenlift?</h2>",
    "<h2>Wo liegt die Grenze bei sehr engen Wendeltreppen?</h2>",
    "<h2>Was sagen die Ab-Preise konkret — und was nicht?</h2>",
    "<h2>Warum passt eine gebrauchte kurvige Schiene nicht auf Ihre Treppe?</h2>",
    "<h2>Warum ändert die Treppenform nichts am Pflegekassen-Zuschuss?</h2>",
    "<h2>Was tun, wenn ein Sitzlift nicht passt?</h2>",
    # Kernzahlen
    "ab 5.300 Euro", "ab 10.000 Euro", "ab 5.800 Euro", "4.180 Euro", "16.720 Euro",
    "20 Prozent", "5.820 Euro", "drei Wochen", "09.12.2026",
    # Struktur
    '<summary><h4>', '</h4></summary>', 'article-toc-cols', 'start="9"',
    'href="#abschnitt-15"', 'id="abschnitt-15"', "Checkliste: das Aufmaß-Gespräch",
    'name="robots" content="index,follow"',
    '<link rel="canonical" href="https://zuhausebleiben-kompass.de/treppenlift-kurvige-treppe.html">',
]
ABSENZ = [
    "Mieten bei kurviger Treppe: die Ausnahme",      # alte H2
    "Gebraucht kaufen: die Schiene passt nicht",     # alte H2
    "Der Pflegekassen-Zuschuss gilt unabhängig von der Treppenform",  # alte H2
    "Alternativen, wenn ein Sitzlift nicht passt",   # alte H2
]

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) KurvenliftReadback/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read().decode("utf-8", errors="replace")

deadline = time.time() + 600
page = None
while time.time() < deadline:
    try:
        status, page = fetch(URL)
        if status == 200 and '<summary><h4>' in page:
            print(f"Deploy live (poll): {URL} -> 200 mit FAQ-h4")
            break
        print(f"poll: 200 ohne neues Markup (alte Version)...")
    except Exception as e:
        print(f"poll: {e}")
    time.sleep(20)
else:
    print("FAIL: Deploy nach 10 min nicht live")
    sys.exit(1)

fails = []
for n in NEEDLES:
    if n not in page:
        fails.append(f"fehlt live: {n}")
print(f"summary-h4 count live: {page.count('<summary><h4>')} (6 erwartet)")
if page.count('<summary><h4>') != 6:
    fails.append("summary-h4 count != 6")
for a in ABSENZ:
    if a in page:
        fails.append(f"alte Spur live: {a}")
# Korpus
try:
    s, corpus = fetch("https://zuhausebleiben-kompass.de/llms-full.txt")
    if s == 200:
        for h in ["Was heißt die Kurve für den Treppenlift?", "Warum passt eine gebrauchte kurvige Schiene nicht auf Ihre Treppe?"]:
            if h not in corpus:
                fails.append(f"Korpus live ohne: {h}")
    else:
        fails.append(f"llms-full status {s}")
except Exception as e:
    fails.append(f"llms-full fetch: {e}")

if fails:
    print("FAILS:", len(fails))
    for f in fails:
        print(" FAIL:", f)
    sys.exit(1)
print(f"ALL PASS ({len(NEEDLES)} Needles + {len(ABSENZ)} Absenzen + Korpus + counts)")
