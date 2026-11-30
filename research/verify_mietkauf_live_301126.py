#!/usr/bin/env python3
"""Live-Readback treppenlift-mieten-oder-kaufen 30.11.2026 — PUBLIC URL nach CI-Success.
Deploy-Lage: GitHub Pages hinkt hinter CI her -> URL-Poll bis 200 mit neuem Content (max 8 Min), dann Gates."""
import pathlib
import re
import subprocess
import sys
import time

BASE = "https://zuhausebleiben-kompass.de"
ART = BASE + "/treppenlift-mieten-oder-kaufen.html"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

fails = []


def check(label, ok, *info):
    print(("OK  " if ok else "FAIL"), label, *info)
    if not ok:
        fails.append((label, *info))


def get(url, timeout=40):
    r = subprocess.run(["curl", "-sS", "-L", "--max-time", str(timeout), "-A", UA, url],
                       capture_output=True, text=True)
    return r.stdout or ""


def code(url):
    r = subprocess.run(["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "-A", UA, url],
                       capture_output=True, text=True)
    return r.stdout.strip()


# 1) Deploy-Poll (Statuscode + neuer Content)
print("Polling", ART)
deadline = time.time() + 8 * 60
page = ""
while time.time() < deadline:
    if code(ART) == "200":
        page = get(ART)
        if "Treppenlift mieten oder kaufen" in page and "treppenlift-mietkauf-entscheidung.svg" in page:
            print("deployed (poll erkannt)")
            break
    print("  noch nicht live, retry...")
    time.sleep(25)
else:
    print("FAIL deploy-poll timeout")
    sys.exit(1)

# 2) Robots/Canonical
m = re.search(r'<meta name="robots" content="([^"]*)"', page)
check("robots index,follow", bool(m) and m.group(1) == "index,follow", m.group(1) if m else None)
check("kein noindex", "noindex" not in page)
c = re.search(r'<link rel="canonical" href="([^"]*)"', page)
check("canonical", bool(c) and c.group(1) == ART, c.group(1) if c else None)

# 3) Kern-Needles live
NEEDLES = [
    "Treppenlift mieten oder kaufen? Die Entscheidung mit Zahlen",
    "23,6 Monaten Nutzung",
    "rechnerische Gleichstand",
    "Break-even bei rund 44 Monaten",
    "länger als 2 bis 3 Jahre",
    "weniger als drei bis vier Jahre",
    "Die Zuschüsse dürfen einen Betrag in Höhe von 4 180 Euro je Maßnahme nicht übersteigen",
    "Diesen Zuschuss können Sie nicht mehr beantragen",
    "vor dem Abschluss von Lieferungs- oder Leistungsverträgen oder dem Kaufvertrag mit einem Finanzierungspartner",
    "Treppenlifte, Senkrecht-, Hebe- oder Plattformlifte installieren",
    "bis 4.180 € – auch bei Miete",
    "oft nicht anrechenbar",
    "Ab 5.300 EUR",
    "Nur 50 % des Kaufpreises bei Montage",
    "Die teuerste Zeile des Mietvertrags bleibt die Mindestlaufzeit",
    "580 Euro als Pflicht weiter",
    "Der Entscheidungspfad in vier Schritten",
    "Ihre Checkliste für das Gespräch mit dem Anbieter",
    "Schematische KI-Illustration mit erfundenen Beispielwerten",
    "geprüft 2026-11-30",
]
for n in NEEDLES:
    check(f"needle: {n[:48]}", n in page)

# 4) Absenzen live
for bad in ["16.720", "awin1.com", 'rel="sponsored"', "Anzeige · Kooperation", "noindex"]:
    check(f"absenz live: {bad} 0x", bad not in page)

# 5) Struktur live
sups = page.count('<sup class="cite">')
check(f"sup-Zitate live ({sups}) > 50", sups > 50, sups)
check("source-Anker 1..12 live", all(f'id="source-{n}"' in page for n in range(1, 13)))
check("related 3 live (mieten, gebraucht, finanzierung)",
      len(re.findall(r'<section class="related">.*?</section>', page, re.S)) == 1
      and "treppenlift-mieten.html" in page and "gebraucht-oder-neu.html" in page and "treppenlift-finanzierung.html" in page)
check("SVG img live", "assets/images/treppenlift-mietkauf-entscheidung.svg" in page)
check("KI-Kennzeichnung live", "Schematische KI-Illustration" in page)
check("FAQ details live", page.count("<details>") == 6, page.count("<details>"))
check("Early-CTA firmen-vergleich live", "Miet- und Kaufangebote vergleichen" in page and "treppenlift-firmen-vergleich.html" in page)
check("Inline-Link zuschuss live", 'href="https://zuhausebleiben-kompass.de/treppenlift-zuschuss.html"' in page)
check("Inline-Link mieten live", 'href="https://zuhausebleiben-kompass.de/treppenlift-mieten.html"' in page)
check("Inline-Link gebraucht live", 'href="https://zuhausebleiben-kompass.de/treppenlift-gebraucht-oder-neu.html"' in page)

# 6) Assets + Register
check("SVG 200", code(BASE + "/assets/images/treppenlift-mietkauf-entscheidung.svg") == "200")
sm = get(BASE + "/sitemap.xml")
check("sitemap enthält Artikel", "treppenlift-mieten-oder-kaufen.html" in sm)
check("sitemap enthält 7 Regionen", all(f"/region/{r}.html" in sm for r in
                                        ["nordrhein-westfalen", "bayern", "sachsen", "baden-wuerttemberg", "hessen", "niedersachsen", "mecklenburg-vorpommern"]))
rss = get(BASE + "/rss.xml")
check("RSS enthält Artikel", "treppenlift-mieten-oder-kaufen" in rss)
check("RSS 43 items", rss.count("<item>") == 43, rss.count("<item>"))
home = get(BASE + "/index.html")
check("Homepage verlinkt Artikel", "treppenlift-mieten-oder-kaufen" in home)
llms = get(BASE + "/llms.txt")
check("llms.txt enthält Artikel+Summary", "treppenlift-mieten-oder-kaufen" in llms and "Break-even bei 23,6 Monaten" in llms)
robots_txt = get(BASE + "/robots.txt")
check("robots.txt ok", "Sitemap" in robots_txt)

print()
if fails:
    print("FAILS:", len(fails))
    sys.exit(1)
print("ALL PASS")
