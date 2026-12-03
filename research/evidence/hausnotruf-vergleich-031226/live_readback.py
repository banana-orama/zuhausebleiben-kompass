#!/usr/bin/env python3
"""Live-Readback nach Deploy des Kriterien-/Testsiegel-Commits c697f71 (03.12.2026)."""
import re
import sys
import urllib.request

URL = "https://zuhausebleiben-kompass.de/hausnotruf-kosten-anbieter-vergleich.html"
NEEDLES = [
    # 7-Verbände-Tabelle: eigene Frage-Sektion, Inhalt unverändert
    "<h2>Welche Preise nennen die großen Hausnotruf-Verbände?</h2>",
    "Grundsicherheit 27,00",
    "Komplettsicherheit Plus 64,90",
    "&gt; 27 Euro monatlich",
    "54,99",
    "Diakonia Viersen",
    "AWO Duisburg",
    "meist 27 bis 40 Euro monatlich",
    # Kriterien-Sektion
    "<h2>Worauf sollten Sie Hausnotruf-Anbieter vor Vertragsabschluss prüfen?</h2>",
    "Vier Kriterien entscheiden",
    "1) Laufzeit:",
    "monatlicher Kündbarkeit zum Monatsende",
    "2) Kündigung:",
    "gesetzliche Widerrufsrecht",
    "3) Geräterückgabe:",
    "Notrufknopf und hinterlegten Schlüsseln",
    "4) Datenschutz:",
    "per E-Mail ein, damit sie belegbar bleiben",
    # Testsiegel-Sektion
    "<h2>Was sagt der Stiftung-Warentest-Test von 2018?</h2>",
    "testete neun Hausnotrufdienste (Ausgabe 8/2018)",
    "von befriedigend bis mangelhaft",
    "kein Anbieter war uneingeschränkt zu empfehlen",
    "als Testsieger hervor",
    "Note 2,7 (Befriedigend)",
    "Der Test stammt von 2018",
    # Quellen [13]/[14]
    "https://www.test.de/Hausnotrufe-im-Test-4270637-0/",
    "https://www.asb-saarland.de/news/archiv/testsieger-hausnotruf",
    "geprüft 2026-12-03",
    'id="source-13"',
    'id="source-14"',
    # Rahmen unverändert
    "<h1>Hausnotruf: Kosten, Anbieter und was Verträge wirklich enthalten</h1>",
    "<title>Hausnotruf: Kosten, Anbieter &amp; Vertrag — ZuhauseBleiben Kompass</title>",
]
ABSENT = ["Testsieger ohne Quellenverweis"]  # Marker-Kriterium unten separat geprüft

req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"})
html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
fails = [n for n in NEEDLES if n not in html]
robots = re.search(r'<meta name="robots" content="([^"]+)"', html)
toc = len(re.findall(r'article-toc.*?</ol>', html, re.S)) > 0
# Testsiegel-Claim muss direkt neben Quellenmarker [14] stehen (Attribution im Satz)
attr_ok = re.search(r"als Testsieger hervor[^<]*<sup[^>]*>.*?\[14\]", html, re.S) is not None
h1s = len(re.findall(r"<h1", html))
sections = len(re.findall(r'<section id="abschnitt-\d+">', html))
print(f"URL: {URL}")
print(f"HTTP OK, {len(html)} bytes | robots={robots.group(1) if robots else '?'} | H1 count={h1s} | sections={sections} | TOC={toc}")
print(f"Testsiegel-Attribution [14] direkt im Satz: {attr_ok}")
print(f"Needles: {len(NEEDLES) - len(fails)}/{len(NEEDLES)} PASS")
if fails:
    print("FAILING NEEDLES:")
    for f in fails:
        print("  -", f[:90])
# Sitemap-Eintrag
sm = urllib.request.urlopen("https://zuhausebleiben-kompass.de/sitemap.xml", timeout=30).read().decode()
print("sitemap entry:", "/hausnotruf-kosten-anbieter-vergleich.html" in sm)
home = urllib.request.urlopen("https://zuhausebleiben-kompass.de/", timeout=30).read().decode()
print("home 200:", len(home) > 1000, "| llms.txt:", end=" ")
llms = urllib.request.urlopen("https://zuhausebleiben-kompass.de/llms-full.txt", timeout=30).read().decode()
print(len(llms) > 10000, "| llms contains Kriterien-H2:", "Worauf sollten Sie Hausnotruf-Anbieter" in llms)
sys.exit(1 if fails else 0)
