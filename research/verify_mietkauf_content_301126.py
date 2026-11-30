#!/usr/bin/env python3
"""Content-Gate treppenlift-mieten-oder-kaufen 30.11.2026 (LAUNCH-dist).

Prüft: robots index,follow, Canonical, Title==JSON+Suffix, JSON-vs-HTML-Vollständigkeit
(h1/intro/sections/paragraphs/bullets/table headers+cells/note/paragraphs_after/faq/sources),
Zitat-Sups, source-Anker 1-12, Related (cross-links: mieten, gebraucht-oder-neu, finanzierung),
Early-CTA (checklist_top -> #abschnitt-8, compare_top -> firmen-vergleich specialMap),
Inline-Links (mieten, gebraucht-oder-neu, zuschuss), SVG (alt+caption+KI-Kennzeichnung),
JSON-LD (Article+Breadcrumb+FAQPage), Kern-Needles, Absenzen (16.720, awin, sponsored, noindex).
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ART = json.loads((ROOT / "content-ready/treppenlift-mieten-oder-kaufen.json").read_text(encoding="utf-8"))
PAGE = (ROOT / "dist/treppenlift-mieten-oder-kaufen.html").read_text(encoding="utf-8")

fails = []


def check(label, ok, *info):
    print(("OK  " if ok else "FAIL"), label, *info)
    if not ok:
        fails.append((label, *info))


def clean(s):
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    s = s.replace("\u00ad", "").replace("\xa0", " ")
    return re.sub(r"\s+", " ", s).strip()


body = PAGE
# robots / canonical / title
check("robots index,follow", 'name="robots" content="index,follow"' in PAGE)
check("kein noindex", "noindex" not in PAGE)
check("Canonical", f'href="https://zuhausebleiben-kompass.de/treppenlift-mieten-oder-kaufen.html"' in PAGE)
title = PAGE.split("<title>")[1].split("</title>")[0]
check("title == JSON + suffix", title == ART["title"] + " — ZuhauseBleiben Kompass", title)
check("h1 == JSON", "<h1>" + html.escape(ART["h1"]) + "</h1>" in PAGE, ART["h1"])

# JSON-vs-HTML Vollständigkeit
plain = clean(PAGE)
missing = []
for p in (ART["intro"] if isinstance(ART["intro"], list) else [ART["intro"]]):
    needle = clean(re.sub(r"\[([^\[\]]+)\]\((/[a-z0-9/\-]+\.html)\)", r"\1", p))
    if needle.replace("*", "") not in plain.replace("*", ""):
        missing.append(("intro", p[:60]))
for i, s in enumerate(ART["sections"], 1):
    if html.escape(s["heading"]) not in PAGE:
        missing.append((f"heading-{i}", s["heading"]))
    for p in s.get("paragraphs", []):
        needle = clean(re.sub(r"\[([^\[\]]+)\]\((/[a-z0-9/\-]+\.html)\)", r"\1", p))
        if needle.replace("*", "") not in plain.replace("*", ""):
            missing.append((f"sec{i}-para", p[:60]))
    for p in s.get("paragraphs_after", []):
        needle = clean(p)
        if needle.replace("*", "") not in plain.replace("*", ""):
            missing.append((f"sec{i}-after", p[:60]))
    for b in s.get("bullets", []):
        needle = clean(b)
        if needle.replace("*", "") not in plain.replace("*", ""):
            missing.append((f"sec{i}-bullet", b[:60]))
    t = s.get("table")
    if t:
        for h in t["headers"]:
            if html.escape(h) not in PAGE:
                missing.append((f"sec{i}-th", h))
        for row in t["rows"]:
            for c in row:
                needle = clean(c)
                if needle.replace("*", "") not in plain.replace("*", ""):
                    missing.append((f"sec{i}-td", c[:60]))
for f in ART["faqs"]:
    if html.escape(f["question"]) not in PAGE:
        missing.append(("faq-q", f["question"]))
    needle = clean(f["answer"])
    if needle.replace("*", "") not in plain.replace("*", ""):
        missing.append(("faq-a", f["answer"][:60]))
for s in ART["sources"]:
    if s["url"] not in PAGE:
        missing.append(("source-url", s["url"][:70]))
check(f"JSON-vs-HTML vollstaendig ({len(missing)} fehlend)", not missing, missing[:4])

# Sups + Anker
sups = len(re.findall(r'sup class="cite"', PAGE))
check(f"{sups} Zitat-Sups > 50", sups > 50, sups)
anchors = [f'id="source-{i}"' in PAGE for i in range(1, 13)]
check("source-Anker 1..12", all(anchors))

# Related (cross-links zuerst: mieten, gebraucht-oder-neu, finanzierung)
rel = re.search(r'<section class="related">.*?</section>', PAGE, re.S).group(0)
rel_hrefs = re.findall(r'href="([^"]+)"', rel)
check("Related exakt 3", len(rel_hrefs) == 3, rel_hrefs)
check("Related[0] = treppenlift-mieten", "treppenlift-mieten." in rel_hrefs[0], rel_hrefs)
check("Related[1] = gebraucht-oder-neu", "gebraucht-oder-neu" in rel_hrefs[1], rel_hrefs)
check("Related[2] = finanzierung", "finanzierung" in rel_hrefs[2], rel_hrefs)

# Early-CTA: checklist_top -> #abschnitt-8 (Checkliste ist Abschnitt 8), compare_top -> firmen-vergleich
cta = re.search(r'<div class="reader-actions"[^>]*>.*?</div>', PAGE, re.S).group(0)
check("checklist_top -> #abschnitt-8", 'href="#abschnitt-8"' in cta and 'data-cta-id="checklist_top"' in cta, cta[:120])
check("compare_top -> firmen-vergleich + Label", 'data-cta-id="compare_top"' in cta and "/treppenlift-firmen-vergleich.html" in cta and "Miet- und Kaufangebote vergleichen" in cta)

# Inline-Links
check("Inline-Link -> treppenlift-mieten.html", 'href="https://zuhausebleiben-kompass.de/treppenlift-mieten.html"' in PAGE)
check("Inline-Link -> gebraucht-oder-neu.html", 'href="https://zuhausebleiben-kompass.de/treppenlift-gebraucht-oder-neu.html"' in PAGE)
check("Inline-Link -> zuschuss.html", 'href="https://zuhausebleiben-kompass.de/treppenlift-zuschuss.html"' in PAGE)

# SVG
check("SVG eingebunden mit width/height", 'src="https://zuhausebleiben-kompass.de/assets/images/treppenlift-mietkauf-entscheidung.svg"' in PAGE and 'width="1100"' in PAGE)
check("SVG alt = JSON alt", html.escape(ART["image"]["alt"]) in PAGE)
check("KI-Kennzeichnung in Caption", "Schematische KI-Illustration" in PAGE)

# JSON-LD
ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', PAGE, re.S)
graph = json.loads(ld[0])["@graph"]
types = [g["@type"] for g in graph]
check("JSON-LD 3 Typen (Article/BreadcrumbList/FAQPage)", sorted(types) == ["Article", "BreadcrumbList", "FAQPage"], types)

# Kern-Needles
for needle in ["23,6", "4 180 Euro je Maßnahme", "Diesen Zuschuss können Sie nicht mehr beantragen",
               "vor dem Abschluss von Lieferungs- oder Leistungsverträgen", "Treppenlifte, Senkrecht-, Hebe- oder Plattformlifte installieren",
               "Break-even bei rund 44 Monaten", "länger als 2 bis 3 Jahre", "weniger als drei bis vier Jahre",
               "oft nicht anrechenbar", "bis 4.180 €", "Ab 5.300 EUR", "Ab 10.000 EUR",
               "Nur 50 % des Kaufpreises bei Montage", "Mindestlaufzeit", "geprüft 2026-11-30"]:
    check(f"Needle: {needle[:44]}", needle in plain)

# Absenzen
for absent in ["16.720", "awin", "sponsored", "Anzeige · Kooperation", "€ 16", "U+00AD"]:
    check(f"Absenz: {absent}", absent not in PAGE)

print(f"\nContent-Gate: {len(fails)} FAILS")
if fails:
    sys.exit(1)
print("ALL PASS")
