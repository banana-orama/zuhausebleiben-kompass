#!/usr/bin/env python3
"""Live-Readback Briefing 11 (Wohnberatung) 30.11.2026 — PUBLIC URL nach CI-Success.
Deploy-Lage: GitHub Pages hinkt hinter CI her -> URL-Poll bis 200 (max 8 Min), dann Gates.
"""
import pathlib
import re
import subprocess
import sys
import time

BASE = "https://zuhausebleiben-kompass.de"
ART = BASE + "/wohnberatung-anlaufstellen.html"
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


# 1) Deploy-Poll
print("Polling", ART)
deadline = time.time() + 8 * 60
page = ""
while time.time() < deadline:
    if code(ART) == "200":
        page = get(ART)
        if "Wohnberatung" in page and "wohnberatung-stellen-weg.svg" in page:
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

# 3) Kern-Needles live (Fach-Begriffe + Kostenwahrheit + Tabellen-/FAQ-Inhalte)
NEEDLES = [
    "Wohnberatung für Wohnraumanpassung: Wer berät Sie kostenlos?",
    "kostenlos und freiwillig",
    "spätestens innerhalb von zwei Wochen nach Antragseingang",
    "sofern die zuständige oberste Landesbehörde dies bestimmt",
    "anbieterneutral",
    "Bundesarbeitsgemeinschaft Wohnraumanpassung",
    "Verein Barrierefrei Leben",
    "Bayerische Ministerium für Familie, Arbeit und Soziales",
    "Checkliste: So bereiten Sie das Beratungsgespräch vor",
    "Grenzen und ehrliche Einordnung",
    "geprüft 2026-11-30",
]
for n in NEEDLES:
    check(f"needle: {n[:46]}", n in page)

# 4) Absenzen live
for bad in ["4.180", "awin1.com", 'rel="sponsored"', "Anzeige · Kooperation", "noindex"]:
    check(f"absenz live: {bad} 0x", bad not in page)

# 5) Struktur live
check("sup-Zitate live", page.count('<sup class="cite">') >= 20, page.count('<sup class="cite">'))
check("source-Anker 1..7 live", all(f'id="source-{n}"' in page for n in range(1, 8)))
check("related 3 live", len(re.findall(r'<section class="related">.*?</section>', page, re.S)) == 1)
check("SVG img live", 'assets/images/wohnberatung-stellen-weg.svg' in page)
check("KI-Kennzeichnung live", "KI-unterstützt erstellte Schema-Grafik" in page)
check("FAQ details live", page.count("<details>") == 6, page.count("<details>"))
check("Early-CTA wohnumfeld live", "wohnumfeldverbesserung-beantragen.html" in page)

# 6) Assets + Register
check("SVG 200", code(BASE + "/assets/images/wohnberatung-stellen-weg.svg") == "200")
sm = get(BASE + "/sitemap.xml")
check("sitemap enthält Artikel", "wohnberatung-anlaufstellen.html" in sm)
check("sitemap enthält 7 Regionen", all(f"/region/{r}.html" in sm for r in
                                        ["nordrhein-westfalen", "bayern", "sachsen", "baden-wuerttemberg", "hessen", "niedersachsen", "mecklenburg-vorpommern"]))
rss = get(BASE + "/rss.xml")
check("RSS enthält Artikel", "wohnberatung-anlaufstellen" in rss)
check("RSS 42 items", rss.count("<item>") == 42, rss.count("<item>"))
home = get(BASE + "/index.html")
check("Homepage verlinkt Artikel", "wohnberatung-anlaufstellen" in home)
llms = get(BASE + "/llms.txt")
check("llms.txt enthält Artikel+Summary", "wohnberatung-anlaufstellen" in llms and "Wer bei Wohnraumanpassung kostenlos" in llms)
robots_txt = get(BASE + "/robots.txt")
check("robots.txt ok", "Sitemap" in robots_txt)

print()
if fails:
    print("FAILS:", len(fails))
    sys.exit(1)
print("ALL PASS")
