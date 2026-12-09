#!/usr/bin/env python3
"""Live-Readback Kurvenlift-Artikel auf https://zuhausebleiben-kompass.de nach CI 48264151846 (SHA 4392b48).
Pollt die neue URL bis 200 (GitHub-Pages-Deploy laggt CI-Erfolg), prueft dann Inhalt, Robots, Sitemap,
Cross-Links auf den 3 Hosts, llms.txt/Korpus-Eintrag und die SVG-Asset-URL."""
import subprocess, sys, time, re, json

BASE = "https://zuhausebleiben-kompass.de"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"

def fetch(path, timeout=30):
    r = subprocess.run(["curl", "-sL", "-A", UA, "-w", "\n%{http_code}", "--max-time", str(timeout), BASE + path],
                       capture_output=True, text=True)
    body = r.stdout.rsplit("\n", 1)[0]
    code = r.stdout.rsplit("\n", 1)[-1].strip()
    return code, body

url = "/treppenlift-kurvige-treppe.html"
deadline = time.time() + 600
code = None
while time.time() < deadline:
    code, body = fetch(url, timeout=20)
    print(f"poll {url} -> HTTP {code}")
    if code == "200":
        break
    time.sleep(25)
if code != "200":
    print("FAIL: neue URL nicht 200 innerhalb 10 min")
    sys.exit(1)

fails = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" | " + detail if detail else ""))
    if not ok:
        fails.append(name)

check("robots launch index,follow", 'name="robots" content="index,follow"' in body)
check("H1 enthaelt Query-Wortform", "Treppenlift für kurvige Treppen" in re.sub(r"\s+", " ", body))
check("TK-Ab-Preise live (5.300/10.000)", ("ab 5.300 Euro" in body and "ab 10.000 Euro" in body))
check("TK-Note mit Abrufdatum 09.12.2026", "09.12.2026" in body)
check("§40-Zahlen live (4.180/16.720)", ("4.180 Euro je Maßnahme" in body and "16.720 Euro" in body))
check("Lifta-Grenze enge Wendeltreppen", "sehr enge Wendeltreppen" in body)
check("7 Quellen gelistet", body.count('id="source-') == 7, f"count={body.count(chr(34)+'id='+chr(34)+'source-')}" )
check("Early-CTA Checkliste #abschnitt-8", 'href="#abschnitt-8"' in body and "Zur Checkliste" in body)
check("SVG-Asset referenziert", "treppenlift-kurvige-treppe-schienenverlaeufe.svg" in body)
check("rel-sourced Quellen-Links", "gesetze-im-internet.de/sgb_11/__40.html" in body and "lifta.de" in body)

code2, svg = fetch("/assets/images/treppenlift-kurvige-treppe-schienenverlaeufe.svg", timeout=20)
check("SVG live 200 mit Marker 1-4", code2 == "200" and "mknum" in svg and ">4<" in svg, f"http={code2}")

code3, sitemap = fetch("/sitemap.xml", timeout=20)
check("Artikel in Live-Sitemap", code3 == "200" and "treppenlift-kurvige-treppe.html" in sitemap, f"http={code3}")

for host in ["treppenlift-kosten", "treppenlift-gebraucht-oder-neu", "treppenlift-mieten"]:
    c, h = fetch(f"/{host}.html", timeout=20)
    m = re.search(r'<section class="related">[\s\S]*?</section>', h)
    first = re.findall(r'href="[^"]*?/([\w-]+)\.html"', m.group(0))[0] if m else "?"
    check(f"Cross-Link auf {host} (Front-Position)", c == "200" and first == "treppenlift-kurvige-treppe", f"first={first}")

code4, llms = fetch("/llms.txt", timeout=20)
check("llms.txt enthaelt neuen Slug+Summary", code4 == "200" and "treppenlift-kurvige-treppe" in llms, f"http={code4}")
code5, corpus = fetch("/llms-full.txt", timeout=30)
check("Korpus enthaelt Artikel-Inhalt", code5 == "200" and "gebogene Schiene" in corpus, f"http={code5}")

print("\nERGEBNIS:", "0 FAILS" if not fails else f"{len(fails)} FAILS: {fails}")
sys.exit(1 if fails else 0)
